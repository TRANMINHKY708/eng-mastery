from django.conf import settings
from django.db import models
from django.utils import timezone

from apps.common.models import TimeStampedUUIDModel
from apps.curriculum.models import CEFRBand, ContentStatus, LearningObjective
from apps.exercises.models import Exercise, Question


class AssessmentBlueprint(TimeStampedUUIDModel):
    class AssessmentType(models.TextChoices):
        DIAGNOSTIC = "diagnostic", "Diagnostic Placement"
        LESSON = "lesson", "Lesson Assessment"
        MODULE = "module", "Module Assessment"
        LEVEL = "level", "Level Assessment"
        PRACTICE = "practice", "Practice Assessment"
        PROGRESS = "progress", "Progress Snapshot"

    code = models.CharField(max_length=64, db_index=True)
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True, default="")
    assessment_type = models.CharField(max_length=24, choices=AssessmentType.choices, db_index=True)
    level = models.ForeignKey(CEFRBand, null=True, blank=True, on_delete=models.PROTECT)
    version = models.PositiveIntegerField(default=1)
    config = models.JSONField(default=dict, blank=True)
    status = models.CharField(max_length=24, choices=ContentStatus.choices, default=ContentStatus.PUBLISHED)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["code", "version"], name="unique_assessment_blueprint_version"),
        ]
        ordering = ["code", "-version"]


class AssessmentBlueprintItem(TimeStampedUUIDModel):
    blueprint = models.ForeignKey(AssessmentBlueprint, on_delete=models.CASCADE, related_name="items")
    exercise = models.ForeignKey(Exercise, null=True, blank=True, on_delete=models.PROTECT)
    question = models.ForeignKey(Question, null=True, blank=True, on_delete=models.PROTECT)
    sequence = models.PositiveSmallIntegerField(default=1)
    weight = models.FloatField(default=1.0)
    skill = models.CharField(max_length=16, db_index=True)
    target_band = models.ForeignKey(CEFRBand, null=True, blank=True, on_delete=models.PROTECT)
    objective = models.ForeignKey(LearningObjective, null=True, blank=True, on_delete=models.SET_NULL)

    class Meta:
        ordering = ["blueprint", "sequence"]


class AssessmentSession(TimeStampedUUIDModel):
    class Status(models.TextChoices):
        IN_PROGRESS = "in_progress", "In Progress"
        SUBMITTED = "submitted", "Submitted"
        SCORED = "scored", "Scored"

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="assessment_sessions")
    blueprint = models.ForeignKey(AssessmentBlueprint, on_delete=models.PROTECT, related_name="sessions")
    status = models.CharField(max_length=24, choices=Status.choices, default=Status.IN_PROGRESS, db_index=True)
    started_at = models.DateTimeField(default=timezone.now)
    submitted_at = models.DateTimeField(null=True, blank=True)
    score = models.FloatField(null=True, blank=True)
    max_score = models.FloatField(default=0.0)
    result_summary = models.JSONField(default=dict, blank=True)

    class Meta:
        ordering = ["-started_at"]


class AssessmentResponse(TimeStampedUUIDModel):
    session = models.ForeignKey(AssessmentSession, on_delete=models.CASCADE, related_name="responses")
    item = models.ForeignKey(AssessmentBlueprintItem, on_delete=models.PROTECT)
    response = models.JSONField(default=dict)
    score = models.FloatField(null=True, blank=True)
    feedback = models.JSONField(default=dict, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["session", "item"], name="unique_assessment_session_item"),
        ]


class SkillEvidence(TimeStampedUUIDModel):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="skill_evidence")
    skill = models.CharField(max_length=16, db_index=True)  # GRA, VOC, PRO, LIS, SPE, REA, WRI, COM
    level = models.ForeignKey(CEFRBand, null=True, blank=True, on_delete=models.PROTECT)
    objective = models.ForeignKey(LearningObjective, null=True, blank=True, on_delete=models.SET_NULL)
    cognitive_dimension = models.CharField(max_length=1, default="U")  # R, U, A, T
    source_type = models.CharField(max_length=32)  # attempt, review, assessment, writing, speaking, communication
    source_id = models.UUIDField()
    session_key = models.CharField(max_length=64, blank=True, default="")
    score = models.FloatField()  # 0..100 normalized
    rubric_version = models.CharField(max_length=64, blank=True, default="")
    evidence_at = models.DateTimeField(default=timezone.now, db_index=True)

    class Meta:
        constraints = [
            models.CheckConstraint(condition=models.Q(score__gte=0.0, score__lte=100.0), name="skill_evidence_score_0_100"),
        ]
        indexes = [models.Index(fields=["user", "skill", "evidence_at"])]
        ordering = ["-evidence_at"]


class MasterySnapshot(TimeStampedUUIDModel):
    class Status(models.TextChoices):
        INSUFFICIENT_EVIDENCE = "insufficient_evidence", "Insufficient Evidence"
        DEVELOPING = "developing", "Developing"
        PROFICIENT = "proficient", "Proficient"
        MASTERED = "mastered", "Mastered"

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="mastery_snapshots")
    objective = models.ForeignKey(LearningObjective, on_delete=models.CASCADE, related_name="mastery_snapshots")
    model_version = models.CharField(max_length=32, default="1.0.0")
    r_score = models.FloatField(default=0.0)
    u_score = models.FloatField(default=0.0)
    a_score = models.FloatField(default=0.0)
    t_score = models.FloatField(default=0.0)
    score = models.FloatField(default=0.0)
    status = models.CharField(max_length=32, choices=Status.choices, default=Status.INSUFFICIENT_EVIDENCE)
    evidence_count = models.PositiveIntegerField(default=0)
    distinct_sessions = models.PositiveIntegerField(default=0)
    calculated_at = models.DateTimeField(default=timezone.now)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["user", "objective"], name="unique_user_objective_mastery"),
        ]
        ordering = ["-calculated_at"]


class LevelEstimate(TimeStampedUUIDModel):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="level_estimates")
    band = models.ForeignKey(CEFRBand, on_delete=models.PROTECT)
    skill = models.CharField(max_length=16, db_index=True)
    estimate = models.FloatField()  # 0..100 confidence-adjusted indicator
    confidence = models.CharField(max_length=24, default="low")  # low, medium, high
    evidence_count = models.PositiveIntegerField(default=0)
    model_version = models.CharField(max_length=32, default="1.0.0")
    limitations_note = models.TextField(
        default="Internal learning estimate based on recorded evidence; NOT an official CEFR certification."
    )
    calculated_at = models.DateTimeField(default=timezone.now)

    class Meta:
        indexes = [models.Index(fields=["user", "skill", "calculated_at"])]
        ordering = ["-calculated_at"]
