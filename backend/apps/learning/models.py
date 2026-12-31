from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models
from django.utils import timezone

from apps.accounts.models import ConsentRecord
from apps.common.models import TimeStampedUUIDModel
from apps.curriculum.models import CEFRBand, Lesson, LessonBlock, LessonVersion, Module
from apps.exercises.models import Exercise, Question, Rubric
from apps.media.models import MediaAsset


class LearningPath(TimeStampedUUIDModel):
    class PathType(models.TextChoices):
        ZERO_START = "zero_start", "Zero Start (Pre-A1)"
        PLACEMENT = "placement", "Placement Recommended"
        CUSTOM = "custom", "Custom"

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="learning_paths")
    path_type = models.CharField(max_length=24, choices=PathType.choices, default=PathType.ZERO_START)
    starting_band = models.ForeignKey(CEFRBand, on_delete=models.PROTECT)
    status = models.CharField(max_length=24, default="active", db_index=True)

    class Meta:
        ordering = ["-created_at"]


class PathItem(TimeStampedUUIDModel):
    class State(models.TextChoices):
        LOCKED = "locked", "Locked"
        AVAILABLE = "available", "Available"
        RECOMMENDED = "recommended", "Recommended"
        IN_PROGRESS = "in_progress", "In Progress"
        COMPLETED = "completed", "Completed"
        REVIEW = "review", "Needs Review"

    path = models.ForeignKey(LearningPath, on_delete=models.CASCADE, related_name="items")
    module = models.ForeignKey(Module, null=True, blank=True, on_delete=models.PROTECT)
    lesson = models.ForeignKey(Lesson, null=True, blank=True, on_delete=models.PROTECT)
    sequence = models.PositiveIntegerField(default=1)
    state = models.CharField(max_length=24, choices=State.choices, default=State.AVAILABLE)
    unlock_reason = models.CharField(max_length=255, blank=True, default="")

    class Meta:
        ordering = ["path", "sequence"]


class LessonProgress(TimeStampedUUIDModel):
    class Status(models.TextChoices):
        NOT_STARTED = "not_started", "Not Started"
        IN_PROGRESS = "in_progress", "In Progress"
        COMPLETED = "completed", "Completed"

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="lesson_progress")
    lesson = models.ForeignKey(Lesson, on_delete=models.PROTECT, related_name="learner_progress")
    lesson_version = models.ForeignKey(LessonVersion, on_delete=models.PROTECT)
    status = models.CharField(max_length=24, choices=Status.choices, default=Status.IN_PROGRESS, db_index=True)
    started_at = models.DateTimeField(default=timezone.now)
    completed_at = models.DateTimeField(null=True, blank=True)
    last_position = models.JSONField(default=dict, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["user", "lesson", "lesson_version"], name="unique_user_lesson_version_progress"
            ),
        ]
        ordering = ["-updated_at"]


class SectionProgress(TimeStampedUUIDModel):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="section_progress")
    lesson_version = models.ForeignKey(LessonVersion, on_delete=models.PROTECT)
    block = models.ForeignKey(LessonBlock, on_delete=models.PROTECT)
    state = models.CharField(max_length=24, default="completed")
    completed_at = models.DateTimeField(default=timezone.now)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["user", "lesson_version", "block"], name="unique_user_section_progress"),
        ]


class ExerciseAttempt(TimeStampedUUIDModel):
    class Status(models.TextChoices):
        IN_PROGRESS = "in_progress", "In Progress"
        SUBMITTED = "submitted", "Submitted"
        SCORED = "scored", "Scored"
        REVIEWED = "reviewed", "Reviewed"

    IMMUTABLE_STATUSES = {Status.SUBMITTED, Status.SCORED, Status.REVIEWED}

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="exercise_attempts")
    exercise = models.ForeignKey(Exercise, on_delete=models.PROTECT, related_name="attempts")
    lesson_version = models.ForeignKey(LessonVersion, null=True, blank=True, on_delete=models.PROTECT)
    attempt_number = models.PositiveIntegerField(default=1)
    status = models.CharField(max_length=24, choices=Status.choices, default=Status.IN_PROGRESS, db_index=True)
    started_at = models.DateTimeField(default=timezone.now)
    submitted_at = models.DateTimeField(null=True, blank=True)
    score = models.FloatField(null=True, blank=True)
    max_score = models.FloatField(default=0.0)
    grader_version = models.CharField(max_length=32, blank=True, default="")
    rubric = models.ForeignKey(Rubric, null=True, blank=True, on_delete=models.PROTECT)
    feedback = models.JSONField(default=dict, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["user", "exercise", "attempt_number"], name="unique_user_exercise_attempt_num"
            ),
        ]
        indexes = [models.Index(fields=["user", "created_at"])]
        ordering = ["-created_at"]

    def save(self, *args, **kwargs):
        if self.pk:
            prev = ExerciseAttempt.objects.filter(pk=self.pk).values("status", "score", "submitted_at").first()
            if prev and prev["status"] in self.IMMUTABLE_STATUSES:
                # Only allow transition SUBMITTED -> REVIEWED for manual rubric review; never overwrite scored objective attempt
                if prev["status"] == self.Status.SCORED and self.score != prev["score"]:
                    raise ValidationError("Submitted/scored exercise attempts are immutable.")
        super().save(*args, **kwargs)


class AnswerResponse(TimeStampedUUIDModel):
    attempt = models.ForeignKey(ExerciseAttempt, on_delete=models.CASCADE, related_name="responses")
    question = models.ForeignKey(Question, on_delete=models.PROTECT, related_name="responses")
    response = models.JSONField(default=dict)
    awarded_points = models.FloatField(null=True, blank=True)
    is_correct = models.BooleanField(null=True, blank=True)
    feedback = models.JSONField(default=dict, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["attempt", "question"], name="unique_attempt_question_response"),
        ]


class WritingSubmission(TimeStampedUUIDModel):
    class ReviewStatus(models.TextChoices):
        DRAFT = "draft", "Draft"
        SUBMITTED = "submitted", "Submitted"
        SELF_REVIEWED = "self_reviewed", "Self Reviewed"
        REVIEWED = "reviewed", "Reviewed"

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="writing_submissions")
    exercise = models.ForeignKey(Exercise, on_delete=models.PROTECT, related_name="writing_submissions")
    original_text = models.TextField(blank=True, default="")
    word_count = models.PositiveIntegerField(default=0)
    submitted_at = models.DateTimeField(null=True, blank=True)
    rubric = models.ForeignKey(Rubric, null=True, blank=True, on_delete=models.PROTECT)
    review_status = models.CharField(
        max_length=24, choices=ReviewStatus.choices, default=ReviewStatus.DRAFT, db_index=True
    )
    rubric_scores = models.JSONField(default=dict, blank=True)
    feedback = models.JSONField(default=dict, blank=True)

    class Meta:
        ordering = ["-updated_at"]

    def save(self, *args, **kwargs):
        if self.pk:
            prev = WritingSubmission.objects.filter(pk=self.pk).values("review_status", "original_text").first()
            if prev and prev["review_status"] != self.ReviewStatus.DRAFT and prev["original_text"] != self.original_text:
                raise ValidationError("Original submitted writing snapshot is immutable. Create a revision instead.")
        self.word_count = len(self.original_text.split()) if self.original_text.strip() else 0
        super().save(*args, **kwargs)


class WritingRevision(TimeStampedUUIDModel):
    submission = models.ForeignKey(WritingSubmission, on_delete=models.CASCADE, related_name="revisions")
    revision_number = models.PositiveIntegerField(default=1)
    text = models.TextField()
    word_count = models.PositiveIntegerField(default=0)
    rubric_scores = models.JSONField(default=dict, blank=True)
    feedback = models.JSONField(default=dict, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["submission", "revision_number"], name="unique_writing_revision"),
        ]
        ordering = ["submission", "revision_number"]

    def save(self, *args, **kwargs):
        self.word_count = len(self.text.split()) if self.text.strip() else 0
        super().save(*args, **kwargs)


class SpeakingSubmission(TimeStampedUUIDModel):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="speaking_submissions")
    exercise = models.ForeignKey(Exercise, on_delete=models.PROTECT, related_name="speaking_submissions")
    media_asset = models.ForeignKey(MediaAsset, null=True, blank=True, on_delete=models.SET_NULL)
    consent_record = models.ForeignKey(ConsentRecord, null=True, blank=True, on_delete=models.SET_NULL)
    transcript = models.TextField(blank=True, default="")
    text_fallback = models.TextField(blank=True, default="")
    is_text_fallback = models.BooleanField(default=False)
    self_assessment = models.JSONField(default=dict, blank=True)
    review_status = models.CharField(max_length=24, default="submitted", db_index=True)
    rubric = models.ForeignKey(Rubric, null=True, blank=True, on_delete=models.PROTECT)
    feedback = models.JSONField(default=dict, blank=True)

    class Meta:
        ordering = ["-created_at"]


class LearnerNote(TimeStampedUUIDModel):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="notes")
    target_type = models.CharField(max_length=32, db_index=True)
    target_id = models.UUIDField(db_index=True)
    body = models.TextField()

    class Meta:
        ordering = ["-updated_at"]


class Bookmark(TimeStampedUUIDModel):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="bookmarks")
    target_type = models.CharField(max_length=32, db_index=True)
    target_id = models.UUIDField(db_index=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["user", "target_type", "target_id"], name="unique_user_bookmark"),
        ]
