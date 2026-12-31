from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models

from apps.common.models import TimeStampedUUIDModel
from apps.media.models import Resource


class ContentStatus(models.TextChoices):
    PLANNED = "PLANNED", "Planned"
    OUTLINED = "OUTLINED", "Outlined"
    DRAFT = "DRAFT", "Draft"
    REVIEWED = "REVIEWED", "Reviewed"
    APPROVED = "APPROVED", "Approved"
    PUBLISHED = "PUBLISHED", "Published"
    VERIFIED = "VERIFIED", "Verified"
    ARCHIVED = "ARCHIVED", "Archived"


LEARNER_VISIBLE_STATUSES = {ContentStatus.PUBLISHED, ContentStatus.VERIFIED}
IMMUTABLE_VERSION_STATUSES = {ContentStatus.PUBLISHED, ContentStatus.VERIFIED}


class CEFRBand(TimeStampedUUIDModel):
    code = models.CharField(max_length=16, unique=True, db_index=True)
    name = models.CharField(max_length=64)
    sequence = models.PositiveSmallIntegerField(unique=True)
    descriptor_summary = models.TextField()

    class Meta:
        ordering = ["sequence"]

    def __str__(self) -> str:
        return self.code


class Domain(TimeStampedUUIDModel):
    code = models.CharField(max_length=16, unique=True, db_index=True)
    name = models.CharField(max_length=100)
    description = models.TextField()
    sequence = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["sequence", "code"]

    def __str__(self) -> str:
        return f"{self.code} - {self.name}"


class Competency(TimeStampedUUIDModel):
    code = models.CharField(max_length=64, unique=True, db_index=True)
    domain = models.ForeignKey(Domain, on_delete=models.PROTECT, related_name="competencies")
    level = models.ForeignKey(
        CEFRBand, null=True, blank=True, on_delete=models.PROTECT, related_name="competencies"
    )
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True, default="")

    class Meta:
        ordering = ["code"]
        verbose_name_plural = "Competencies"

    def __str__(self) -> str:
        return f"{self.code}: {self.title}"


class Topic(TimeStampedUUIDModel):
    code = models.CharField(max_length=64, unique=True, db_index=True)
    primary_domain = models.ForeignKey(Domain, on_delete=models.PROTECT, related_name="primary_topics")
    competency = models.ForeignKey(
        Competency, null=True, blank=True, on_delete=models.SET_NULL, related_name="topics"
    )
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True, default="")
    common_misconceptions = models.JSONField(default=list, blank=True)
    status = models.CharField(
        max_length=24, choices=ContentStatus.choices, default=ContentStatus.PLANNED, db_index=True
    )
    metadata = models.JSONField(default=dict, blank=True)

    class Meta:
        ordering = ["code"]
        indexes = [
            models.Index(fields=["primary_domain", "status"]),
        ]

    def __str__(self) -> str:
        return f"{self.code} - {self.title}"


class TopicLevelMapping(TimeStampedUUIDModel):
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE, related_name="level_mappings")
    band = models.ForeignKey(CEFRBand, on_delete=models.PROTECT, related_name="topic_mappings")
    rationale = models.TextField()
    is_primary = models.BooleanField(default=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["topic", "band"], name="unique_topic_band_mapping"),
        ]
        indexes = [models.Index(fields=["band", "is_primary"])]


class TopicDomainMapping(TimeStampedUUIDModel):
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE, related_name="domain_mappings")
    domain = models.ForeignKey(Domain, on_delete=models.PROTECT, related_name="topic_cross_mappings")

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["topic", "domain"], name="unique_topic_domain_mapping"),
        ]


class LearningObjective(TimeStampedUUIDModel):
    code = models.CharField(max_length=80, unique=True, db_index=True)
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE, related_name="objectives")
    statement = models.TextField()
    observable_evidence = models.TextField(blank=True, default="")
    sequence = models.PositiveSmallIntegerField(default=1)

    class Meta:
        ordering = ["topic", "sequence", "code"]

    def __str__(self) -> str:
        return f"{self.code}: {self.statement[:60]}"


class Prerequisite(TimeStampedUUIDModel):
    """Represents that `source_topic` must be learned before `target_topic`."""

    source_topic = models.ForeignKey(
        Topic, on_delete=models.CASCADE, related_name="unlocks_topics"
    )
    target_topic = models.ForeignKey(
        Topic, on_delete=models.CASCADE, related_name="prerequisite_links"
    )
    rationale = models.TextField(blank=True, default="")

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["source_topic", "target_topic"], name="unique_prerequisite_pair"),
            models.CheckConstraint(
                condition=~models.Q(source_topic=models.F("target_topic")),
                name="no_self_prerequisite",
            ),
        ]

    def __str__(self) -> str:
        return f"{self.source_topic.code} -> {self.target_topic.code}"


class Module(TimeStampedUUIDModel):
    code = models.CharField(max_length=64, unique=True, db_index=True)
    band = models.ForeignKey(CEFRBand, on_delete=models.PROTECT, related_name="modules")
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True, default="")
    sequence = models.PositiveSmallIntegerField(default=1)
    status = models.CharField(
        max_length=24, choices=ContentStatus.choices, default=ContentStatus.PLANNED, db_index=True
    )

    class Meta:
        ordering = ["band__sequence", "sequence", "code"]

    def __str__(self) -> str:
        return f"{self.code}: {self.title}"


class ModuleTopic(TimeStampedUUIDModel):
    module = models.ForeignKey(Module, on_delete=models.CASCADE, related_name="module_topics")
    topic = models.ForeignKey(Topic, on_delete=models.PROTECT, related_name="module_memberships")
    sequence = models.PositiveSmallIntegerField(default=1)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["module", "topic"], name="unique_module_topic"),
        ]
        ordering = ["module", "sequence"]


class Lesson(TimeStampedUUIDModel):
    code = models.CharField(max_length=80, unique=True, db_index=True)
    topic = models.ForeignKey(Topic, on_delete=models.PROTECT, related_name="lessons")
    module = models.ForeignKey(
        Module, null=True, blank=True, on_delete=models.SET_NULL, related_name="lessons"
    )
    estimated_minutes = models.PositiveSmallIntegerField(default=15)
    sequence = models.PositiveSmallIntegerField(default=1)
    status = models.CharField(
        max_length=24, choices=ContentStatus.choices, default=ContentStatus.DRAFT, db_index=True
    )
    published_version = models.ForeignKey(
        "LessonVersion",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="+",
    )

    class Meta:
        ordering = ["topic__code", "sequence", "code"]
        constraints = [
            models.CheckConstraint(condition=models.Q(estimated_minutes__gt=0), name="lesson_estimated_minutes_pos"),
        ]

    def __str__(self) -> str:
        return self.code


class LessonVersion(TimeStampedUUIDModel):
    class LanguagePolicy(models.TextChoices):
        VI_FIRST = "vi_first", "Vietnamese explanation, English examples (Pre-A1/A1)"
        BILINGUAL = "bilingual", "Balanced bilingual (A2/B1/B2)"
        EN_FIRST = "en_first", "English-first with optional Vietnamese clarity (C1/C2)"

    lesson = models.ForeignKey(Lesson, on_delete=models.PROTECT, related_name="versions")
    version_number = models.PositiveIntegerField(default=1)
    title = models.CharField(max_length=255)
    summary = models.TextField(blank=True, default="")
    language_policy = models.CharField(
        max_length=24, choices=LanguagePolicy.choices, default=LanguagePolicy.BILINGUAL
    )
    status = models.CharField(
        max_length=24, choices=ContentStatus.choices, default=ContentStatus.DRAFT, db_index=True
    )
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="authored_lesson_versions",
    )
    reviewer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="reviewed_lesson_versions",
    )
    published_at = models.DateTimeField(null=True, blank=True)
    references = models.JSONField(default=list, blank=True)
    editorial_notes = models.TextField(blank=True, default="")

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["lesson", "version_number"], name="unique_lesson_version"),
        ]
        ordering = ["lesson", "-version_number"]

    @property
    def is_immutable(self) -> bool:
        return self.status in IMMUTABLE_VERSION_STATUSES

    def save(self, *args, **kwargs):
        if self.pk:
            existing = LessonVersion.objects.filter(pk=self.pk).values(
                "status", "title", "summary", "language_policy", "references"
            ).first()
            if existing and existing["status"] in IMMUTABLE_VERSION_STATUSES:
                # Only allow status transition PUBLISHED -> VERIFIED or ARCHIVED; never mutate content
                content_changed = (
                    existing["title"] != self.title
                    or existing["summary"] != self.summary
                    or existing["language_policy"] != self.language_policy
                    or existing["references"] != self.references
                )
                if content_changed:
                    raise ValidationError(
                        "Published lesson versions are immutable. Create a new version instead."
                    )
        super().save(*args, **kwargs)

    def __str__(self) -> str:
        return f"{self.lesson.code} v{self.version_number} ({self.status})"


class LessonBlock(TimeStampedUUIDModel):
    class BlockType(models.TextChoices):
        HEADING = "heading", "Heading"
        PARAGRAPH = "paragraph", "Paragraph / Explanation"
        EXAMPLE = "example", "Worked Example"
        TABLE = "table", "Reference Table"
        CALLOUT = "callout", "Callout / Tip"
        COMMON_ERRORS = "common_errors", "Common Errors & Corrections"
        VOCABULARY_NOTE = "vocabulary_note", "Vocabulary Note"
        IMAGE = "image", "Image"
        AUDIO = "audio", "Audio"
        VIDEO_LINK = "video_link", "Video / External Link"
        EXERCISE_REF = "exercise", "Exercise Reference"
        TRANSFER_TASK = "transfer_task", "Skill Transfer Task"

    lesson_version = models.ForeignKey(LessonVersion, on_delete=models.CASCADE, related_name="blocks")
    block_type = models.CharField(max_length=32, choices=BlockType.choices)
    sequence = models.PositiveSmallIntegerField(default=1)
    content = models.JSONField(default=dict)
    resource = models.ForeignKey(
        Resource, null=True, blank=True, on_delete=models.PROTECT, related_name="lesson_blocks"
    )

    class Meta:
        ordering = ["lesson_version", "sequence", "created_at"]

    def save(self, *args, **kwargs):
        if self.lesson_version.is_immutable:
            raise ValidationError("Cannot modify blocks of a published/verified lesson version.")
        super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        if self.lesson_version.is_immutable:
            raise ValidationError("Cannot delete blocks of a published/verified lesson version.")
        return super().delete(*args, **kwargs)


class LessonObjective(TimeStampedUUIDModel):
    lesson_version = models.ForeignKey(
        LessonVersion, on_delete=models.CASCADE, related_name="lesson_objectives"
    )
    objective = models.ForeignKey(
        LearningObjective, on_delete=models.PROTECT, related_name="lesson_links"
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["lesson_version", "objective"], name="unique_lesson_version_objective"),
        ]
