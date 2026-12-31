from django.conf import settings
from django.db import models
from django.utils import timezone

from apps.common.models import TimeStampedUUIDModel


class ReviewItem(TimeStampedUUIDModel):
    class ItemType(models.TextChoices):
        VOCABULARY = "vocabulary", "Vocabulary Sense"
        OBJECTIVE = "objective", "Learning Objective"
        LESSON = "lesson", "Lesson Concept"

    class Status(models.TextChoices):
        ACTIVE = "active", "Active"
        RELEARNING = "relearning", "Relearning"
        SUSPENDED = "suspended", "Suspended"

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="review_items")
    item_type = models.CharField(max_length=24, choices=ItemType.choices, db_index=True)
    item_id = models.UUIDField(db_index=True)
    label = models.CharField(max_length=255, blank=True, default="")
    prompt_data = models.JSONField(default=dict, blank=True)
    due_at = models.DateTimeField(default=timezone.now, db_index=True)
    interval_days = models.FloatField(default=0.0)
    ease_factor = models.FloatField(default=2.5)
    lapse_count = models.PositiveIntegerField(default=0)
    review_count = models.PositiveIntegerField(default=0)
    scheduler_version = models.CharField(max_length=32, default="1.0.0")
    status = models.CharField(max_length=24, choices=Status.choices, default=Status.ACTIVE, db_index=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["user", "item_type", "item_id"], name="unique_user_review_item"),
            models.CheckConstraint(condition=models.Q(ease_factor__gte=1.3), name="review_ease_min_1_3"),
        ]
        indexes = [models.Index(fields=["user", "due_at"])]
        ordering = ["due_at"]


class ReviewEvent(TimeStampedUUIDModel):
    review_item = models.ForeignKey(ReviewItem, on_delete=models.CASCADE, related_name="events")
    response = models.CharField(max_length=16)  # again, hard, good, easy
    duration_seconds = models.PositiveIntegerField(default=0)
    reviewed_at = models.DateTimeField(default=timezone.now, db_index=True)
    outcome = models.CharField(max_length=24, default="correct")
    interval_before = models.FloatField(default=0.0)
    interval_after = models.FloatField(default=1.0)

    class Meta:
        ordering = ["-reviewed_at"]
