from dataclasses import dataclass

from django.db import transaction
from django.utils import timezone

from apps.assessment.models import LevelEstimate, MasterySnapshot, SkillEvidence
from apps.curriculum.models import CEFRBand, LearningObjective

MASTERY_MODEL_VERSION = "1.0.0"

# Canonical weights from 00_FINAL_MASTER_SPECIFICATION.md Section 6.2
DEFAULT_WEIGHTS = {"R": 0.15, "U": 0.25, "A": 0.35, "T": 0.25}


@dataclass(frozen=True)
class MasteryComputation:
    r_score: float
    u_score: float
    a_score: float
    t_score: float
    score: float
    status: str
    evidence_count: int
    distinct_sessions: int
    model_version: str = MASTERY_MODEL_VERSION


def compute_mastery_from_evidence(evidence_rows: list[SkillEvidence]) -> MasteryComputation:
    """
    Implements M = 0.15R + 0.25U + 0.35A + 0.25T.
    Mastered requires:
      - M >= 85
      - every dimension (R, U, A, T) >= 70
      - evidence from at least 2 distinct sessions
      - no single attempt dominating the result (>= 2 evidence items)
    """
    if not evidence_rows:
        return MasteryComputation(
            r_score=0.0,
            u_score=0.0,
            a_score=0.0,
            t_score=0.0,
            score=0.0,
            status=MasterySnapshot.Status.INSUFFICIENT_EVIDENCE,
            evidence_count=0,
            distinct_sessions=0,
        )

    by_dim: dict[str, list[float]] = {"R": [], "U": [], "A": [], "T": []}
    sessions: set[str] = set()
    for row in evidence_rows:
        dim = row.cognitive_dimension if row.cognitive_dimension in by_dim else "U"
        by_dim[dim].append(float(row.score))
        sessions.add(row.session_key or f"{row.source_type}:{row.source_id}")

    def avg(vals: list[float]) -> float:
        return round(sum(vals) / len(vals), 1) if vals else 0.0

    r = avg(by_dim["R"])
    u = avg(by_dim["U"])
    a = avg(by_dim["A"])
    t = avg(by_dim["T"])
    m = round(
        DEFAULT_WEIGHTS["R"] * r
        + DEFAULT_WEIGHTS["U"] * u
        + DEFAULT_WEIGHTS["A"] * a
        + DEFAULT_WEIGHTS["T"] * t,
        1,
    )

    distinct_sessions = len(sessions)
    evidence_count = len(evidence_rows)

    if (
        m >= 85.0
        and r >= 70.0
        and u >= 70.0
        and a >= 70.0
        and t >= 70.0
        and distinct_sessions >= 2
        and evidence_count >= 2
    ):
        status = MasterySnapshot.Status.MASTERED
    elif m >= 65.0 and evidence_count >= 2:
        status = MasterySnapshot.Status.PROFICIENT
    elif evidence_count >= 1:
        status = MasterySnapshot.Status.DEVELOPING
    else:
        status = MasterySnapshot.Status.INSUFFICIENT_EVIDENCE

    return MasteryComputation(
        r_score=r,
        u_score=u,
        a_score=a,
        t_score=t,
        score=m,
        status=status,
        evidence_count=evidence_count,
        distinct_sessions=distinct_sessions,
    )


def recalculate_objective_mastery(user, objective: LearningObjective) -> MasterySnapshot:
    rows = list(SkillEvidence.objects.filter(user=user, objective=objective).order_by("-evidence_at"))
    comp = compute_mastery_from_evidence(rows)
    snap, _ = MasterySnapshot.objects.update_or_create(
        user=user,
        objective=objective,
        defaults={
            "model_version": comp.model_version,
            "r_score": comp.r_score,
            "u_score": comp.u_score,
            "a_score": comp.a_score,
            "t_score": comp.t_score,
            "score": comp.score,
            "status": comp.status,
            "evidence_count": comp.evidence_count,
            "distinct_sessions": comp.distinct_sessions,
            "calculated_at": timezone.now(),
        },
    )
    return snap


@transaction.atomic
def record_attempt_evidence(attempt) -> list[MasterySnapshot]:
    """Records per-question SkillEvidence from a scored ExerciseAttempt and updates MasterySnapshots."""
    exercise = attempt.exercise
    topic = exercise.topic
    skill = topic.primary_domain.code if topic else "GRA"
    primary_mapping = topic.level_mappings.filter(is_primary=True).select_related("band").first() if topic else None
    band = primary_mapping.band if primary_mapping else CEFRBand.objects.order_by("sequence").first()
    session_key = f"attempt:{attempt.id}"

    touched_objectives: dict[str, LearningObjective] = {}
    for resp in attempt.responses.select_related("question", "question__objective").all():
        if resp.awarded_points is None or resp.question.points <= 0:
            continue
        pct = round(min(100.0, max(0.0, (resp.awarded_points / resp.question.points) * 100.0)), 1)
        obj = resp.question.objective or (topic.objectives.first() if topic else None)
        SkillEvidence.objects.create(
            user=attempt.user,
            skill=skill,
            level=band,
            objective=obj,
            cognitive_dimension=resp.question.cognitive_dimension or "U",
            source_type="attempt",
            source_id=attempt.id,
            session_key=session_key,
            score=pct,
            rubric_version=attempt.grader_version or "1.0.0",
        )
        if obj:
            touched_objectives[str(obj.id)] = obj

    snapshots = [recalculate_objective_mastery(attempt.user, obj) for obj in touched_objectives.values()]
    if band:
        update_skill_level_estimate(attempt.user, skill=skill, default_band=band)
    return snapshots


def record_retention_evidence(*, user, objective_id, score: float, source_id) -> MasterySnapshot | None:
    obj = LearningObjective.objects.select_related("topic", "topic__primary_domain").filter(id=objective_id).first()
    if not obj:
        return None
    primary_mapping = obj.topic.level_mappings.filter(is_primary=True).select_related("band").first()
    band = primary_mapping.band if primary_mapping else None
    SkillEvidence.objects.create(
        user=user,
        skill=obj.topic.primary_domain.code,
        level=band,
        objective=obj,
        cognitive_dimension="T",
        source_type="review",
        source_id=source_id,
        session_key=f"review:{source_id}",
        score=min(100.0, max(0.0, float(score))),
        rubric_version="review-scheduler-1.0.0",
    )
    return recalculate_objective_mastery(user, obj)


def update_skill_level_estimate(user, *, skill: str, default_band: CEFRBand | None = None) -> LevelEstimate | None:
    evidences = list(SkillEvidence.objects.filter(user=user, skill=skill).select_related("level").order_by("-evidence_at")[:50])
    if not evidences:
        return None
    avg_score = round(sum(e.score for e in evidences) / len(evidences), 1)
    band = evidences[0].level or default_band or CEFRBand.objects.order_by("sequence").first()
    if not band:
        return None
    count = len(evidences)
    confidence = "high" if count >= 10 else ("medium" if count >= 4 else "low")
    return LevelEstimate.objects.create(
        user=user,
        band=band,
        skill=skill,
        estimate=avg_score,
        confidence=confidence,
        evidence_count=count,
        model_version=MASTERY_MODEL_VERSION,
    )
