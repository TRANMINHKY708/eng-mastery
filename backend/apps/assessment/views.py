from collections import defaultdict

from django.db import transaction
from django.shortcuts import get_object_or_404
from django.utils import timezone
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.assessment.models import (
    AssessmentBlueprint,
    AssessmentResponse,
    AssessmentSession,
    LevelEstimate,
    SkillEvidence,
)
from apps.assessment.services import MASTERY_MODEL_VERSION
from apps.common.exceptions import error_response
from apps.curriculum.models import CEFRBand, LEARNER_VISIBLE_STATUSES
from apps.exercises.grading import GRADER_VERSION, grade_question


class AssessmentAvailableListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        blueprints = AssessmentBlueprint.objects.filter(status__in=LEARNER_VISIBLE_STATUSES).prefetch_related("items")
        return Response(
            {
                "results": [
                    {
                        "id": str(bp.id),
                        "code": bp.code,
                        "title": bp.title,
                        "description": bp.description,
                        "assessment_type": bp.assessment_type,
                        "version": bp.version,
                        "items_count": bp.items.count(),
                        "config": bp.config,
                        "disclaimer": "Estimates starting points per skill; NOT an official CEFR certification.",
                    }
                    for bp in blueprints
                ]
            }
        )


class AssessmentSessionCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        blueprint = get_object_or_404(
            AssessmentBlueprint.objects.prefetch_related("items__question"),
            id=request.data.get("blueprint"),
            status__in=LEARNER_VISIBLE_STATUSES,
        )
        max_score = sum(
            float(item.question.points) * float(item.weight)
            for item in blueprint.items.all()
            if item.question
        )
        session = AssessmentSession.objects.create(
            user=request.user,
            blueprint=blueprint,
            status=AssessmentSession.Status.IN_PROGRESS,
            max_score=round(max_score, 2),
        )
        return Response(self._serialize_session(session), status=status.HTTP_201_CREATED)

    def _serialize_session(self, session: AssessmentSession):
        items = []
        for it in session.blueprint.items.select_related("question", "target_band").order_by("sequence"):
            if not it.question:
                continue
            items.append(
                {
                    "item_id": str(it.id),
                    "sequence": it.sequence,
                    "skill": it.skill,
                    "target_band": it.target_band.code if it.target_band else None,
                    "question_type": it.question.question_type,
                    "prompt": it.question.prompt,
                    "payload": it.question.payload,
                    "points": it.question.points,
                }
            )
        return {
            "id": str(session.id),
            "blueprint_id": str(session.blueprint_id),
            "blueprint_code": session.blueprint.code,
            "blueprint_version": session.blueprint.version,
            "title": session.blueprint.title,
            "assessment_type": session.blueprint.assessment_type,
            "status": session.status,
            "started_at": session.started_at.isoformat(),
            "items": items,
        }


class AssessmentSessionDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, session_id):
        session = get_object_or_404(
            AssessmentSession.objects.select_related("blueprint").prefetch_related("blueprint__items__question", "blueprint__items__target_band"),
            id=session_id,
            user=request.user,
        )
        return Response(AssessmentSessionCreateView()._serialize_session(session))


class AssessmentSessionResponseView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, session_id):
        session = get_object_or_404(AssessmentSession, id=session_id, user=request.user)
        if session.status != AssessmentSession.Status.IN_PROGRESS:
            return error_response(
                code="SESSION_IMMUTABLE",
                message="Submitted assessment sessions cannot be modified.",
                status_code=status.HTTP_409_CONFLICT,
                request=request,
            )
        responses = request.data.get("responses", [])
        if not isinstance(responses, list):
            return error_response(code="VALIDATION_ERROR", message="responses must be a list.", request=request)
        items_by_id = {str(i.id): i for i in session.blueprint.items.all()}
        for r in responses:
            iid = str(r.get("item_id", ""))
            if iid in items_by_id:
                AssessmentResponse.objects.update_or_create(
                    session=session,
                    item=items_by_id[iid],
                    defaults={"response": r.get("response", {})},
                )
        return Response({"saved": len(responses)})


class AssessmentSessionSubmitView(APIView):
    permission_classes = [IsAuthenticated]

    @transaction.atomic
    def post(self, request, session_id):
        session = get_object_or_404(
            AssessmentSession.objects.select_for_update(of=("self",)).select_related("blueprint"),
            id=session_id,
            user=request.user,
        )
        if session.status != AssessmentSession.Status.IN_PROGRESS:
            return Response(session.result_summary)

        incoming = request.data.get("responses")
        items = list(
            session.blueprint.items.select_related("question", "target_band", "objective").order_by("sequence")
        )
        items_by_id = {str(i.id): i for i in items}
        if isinstance(incoming, list):
            for r in incoming:
                iid = str(r.get("item_id", ""))
                if iid in items_by_id:
                    AssessmentResponse.objects.update_or_create(
                        session=session,
                        item=items_by_id[iid],
                        defaults={"response": r.get("response", {})},
                    )

        saved_map = {str(r.item_id): r for r in session.responses.all()}
        total_score = 0.0
        max_score = 0.0
        skill_buckets: dict[str, list[tuple[float, float, CEFRBand | None]]] = defaultdict(list)
        item_results = []

        for item in items:
            if not item.question:
                continue
            max_pts = float(item.question.points) * float(item.weight)
            max_score += max_pts
            resp_obj = saved_map.get(str(item.id))
            resp_payload = resp_obj.response if resp_obj else {}
            grade = grade_question(item.question, resp_payload, {"partial_credit": True})
            awarded = float(grade.awarded_points or 0.0) * float(item.weight)
            total_score += awarded

            if resp_obj:
                resp_obj.score = awarded
                resp_obj.feedback = grade.feedback
                resp_obj.save(update_fields=["score", "feedback", "updated_at"])
            else:
                AssessmentResponse.objects.create(
                    session=session, item=item, response=resp_payload, score=awarded, feedback=grade.feedback
                )

            pct = round((awarded / max_pts) * 100.0, 1) if max_pts > 0 else 0.0
            skill_buckets[item.skill].append((awarded, max_pts, item.target_band))
            SkillEvidence.objects.create(
                user=request.user,
                skill=item.skill,
                level=item.target_band,
                objective=item.objective,
                cognitive_dimension="U",
                source_type="assessment",
                source_id=session.id,
                session_key=f"assessment:{session.id}",
                score=pct,
                rubric_version=f"{session.blueprint.code}:v{session.blueprint.version}",
            )
            item_results.append(
                {
                    "item_id": str(item.id),
                    "skill": item.skill,
                    "awarded": awarded,
                    "max_points": max_pts,
                    "is_correct": grade.is_correct,
                    "explanation": item.question.explanation,
                }
            )

        # Compute skill-specific starting band recommendations (NOT one forced global label!)
        bands_ordered = list(CEFRBand.objects.order_by("sequence"))
        skill_profile = []
        for skill_code, records in skill_buckets.items():
            earned = sum(r[0] for r in records)
            possible = sum(r[1] for r in records)
            pct = round((earned / possible) * 100.0, 1) if possible > 0 else 0.0
            evidence_n = len(records)
            confidence = "medium" if evidence_n >= 3 else "low"

            # Determine highest band passed (>= 70%) or Pre-A1
            recommended_band = bands_ordered[0] if bands_ordered else None
            if pct >= 85 and len(bands_ordered) >= 4:
                recommended_band = bands_ordered[3]  # B1
            elif pct >= 60 and len(bands_ordered) >= 3:
                recommended_band = bands_ordered[2]  # A2
            elif pct >= 35 and len(bands_ordered) >= 2:
                recommended_band = bands_ordered[1]  # A1

            if recommended_band:
                LevelEstimate.objects.create(
                    user=request.user,
                    band=recommended_band,
                    skill=skill_code,
                    estimate=pct,
                    confidence=confidence,
                    evidence_count=evidence_n,
                    model_version=MASTERY_MODEL_VERSION,
                )
            skill_profile.append(
                {
                    "skill": skill_code,
                    "score_pct": pct,
                    "recommended_band": recommended_band.code if recommended_band else "Pre-A1",
                    "confidence": confidence,
                    "evidence_count": evidence_n,
                }
            )

        summary = {
            "session_id": str(session.id),
            "blueprint_code": session.blueprint.code,
            "blueprint_version": session.blueprint.version,
            "grader_version": GRADER_VERSION,
            "score": round(total_score, 2),
            "max_score": round(max_score, 2),
            "skill_profile": skill_profile,
            "items": item_results,
            "limitations": (
                "Skill-specific internal placement estimate only (NOT an official CEFR certification). "
                "Speaking & Writing require dedicated productive task evidence."
            ),
        }
        session.score = round(total_score, 2)
        session.max_score = round(max_score, 2)
        session.submitted_at = timezone.now()
        session.status = AssessmentSession.Status.SCORED
        session.result_summary = summary
        session.save()

        return Response(summary, status=status.HTTP_200_OK)


class AssessmentSessionResultView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, session_id):
        session = get_object_or_404(AssessmentSession, id=session_id, user=request.user)
        if session.status == AssessmentSession.Status.IN_PROGRESS:
            return error_response(code="NOT_SUBMITTED", message="Submit the assessment first.", request=request)
        return Response(session.result_summary)


class PlacementRecommendationView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        latest_diag = (
            AssessmentSession.objects.filter(
                user=request.user,
                blueprint__assessment_type=AssessmentBlueprint.AssessmentType.DIAGNOSTIC,
                status=AssessmentSession.Status.SCORED,
            )
            .order_by("-submitted_at")
            .first()
        )
        if not latest_diag:
            return Response(
                {
                    "has_diagnostic": False,
                    "recommended_mode": "zero_start",
                    "starting_band": "Pre-A1",
                    "skill_profile": [],
                    "disclaimer": "Zero-start from Pre-A1 is always available without taking a placement test.",
                }
            )
        return Response(
            {
                "has_diagnostic": True,
                "session_id": str(latest_diag.id),
                "submitted_at": latest_diag.submitted_at.isoformat() if latest_diag.submitted_at else None,
                "skill_profile": latest_diag.result_summary.get("skill_profile", []),
                "limitations": latest_diag.result_summary.get("limitations", ""),
            }
        )
