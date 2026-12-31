from django.conf import settings
from django.db import models
from django.utils import timezone

from apps.common.models import TimeStampedUUIDModel
from apps.curriculum.models import LessonVersion


class ContentReview(TimeStampedUUIDModel):
    class Decision(models.TextChoices):
        APPROVED = "approved", "Approved"
        CHANGES_REQUESTED = "changes_requested", "Changes Requested"
        REJECTED = "rejected", "Rejected"

    lesson_version = models.ForeignKey(
        LessonVersion, on_delete=models.PROTECT, related_name="reviews"
    )
    reviewer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="content_reviews",
    )
    decision = models.CharField(max_length=32, choices=Decision.choices)
    comments = models.TextField(blank=True, default="")
    checklist = models.JSONField(default=dict, blank=True)
    reviewed_at = models.DateTimeField(default=timezone.now)

    class Meta:
        ordering = ["-reviewed_at"]


class PublicationEvent(TimeStampedUUIDModel):
    class Action(models.TextChoices):
        SUBMITTED_REVIEW = "submitted_review", "Submitted for Review"
        APPROVED = "approved", "Approved"
        PUBLISHED = "published", "Published"
        UNPUBLISHED = "unpublished", "Unpublished"
        VERIFIED = "verified", "Verified"
        ROLLED_BACK = "rolled_back", "Rolled Back"

    lesson_version = models.ForeignKey(
        LessonVersion, on_delete=models.PROTECT, related_name="publication_events"
    )
    actor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="publication_events",
    )
    action = models.CharField(max_length=32, choices=Action.choices, db_index=True)
    timestamp = models.DateTimeField(default=timezone.now, db_index=True)
    metadata = models.JSONField(default=dict, blank=True)

    class Meta:
        ordering = ["-timestamp"]
