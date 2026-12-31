from django.conf import settings
from django.db import models
from django.utils import timezone

from apps.common.models import TimeStampedUUIDModel
from apps.curriculum.models import CEFRBand, ContentStatus, Topic
from apps.media.models import Resource


class LexicalEntry(TimeStampedUUIDModel):
    lemma = models.CharField(max_length=150)
    normalized_lemma = models.CharField(max_length=150, db_index=True)
    language = models.CharField(max_length=16, default="en")
    frequency_band = models.CharField(max_length=32, blank=True, default="")
    source = models.CharField(max_length=255, blank=True, default="Original English Mastery Curated Lexicon")
    license_type = models.CharField(max_length=120, blank=True, default="Original Project Authoring")
    status = models.CharField(
        max_length=24, choices=ContentStatus.choices, default=ContentStatus.PUBLISHED, db_index=True
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["normalized_lemma", "language"], name="unique_normalized_lemma_lang"),
        ]
        ordering = ["normalized_lemma"]

    def save(self, *args, **kwargs):
        self.normalized_lemma = self.lemma.strip().lower()
        super().save(*args, **kwargs)

    def __str__(self) -> str:
        return self.lemma


class LexicalSense(TimeStampedUUIDModel):
    entry = models.ForeignKey(LexicalEntry, on_delete=models.CASCADE, related_name="senses")
    sense_number = models.PositiveSmallIntegerField(default=1)
    part_of_speech = models.CharField(max_length=32, db_index=True)
    definition_en = models.TextField()
    gloss_vi = models.CharField(max_length=255)
    level = models.ForeignKey(CEFRBand, null=True, blank=True, on_delete=models.PROTECT, related_name="lexical_senses")
    topic = models.ForeignKey(Topic, null=True, blank=True, on_delete=models.SET_NULL, related_name="lexical_senses")
    register = models.CharField(max_length=48, blank=True, default="neutral")
    domain_tag = models.CharField(max_length=64, blank=True, default="")
    usage_note = models.TextField(blank=True, default="")
    common_errors = models.JSONField(default=list, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["entry", "sense_number"], name="unique_entry_sense_number"),
        ]
        ordering = ["entry__normalized_lemma", "sense_number"]

    def __str__(self) -> str:
        return f"{self.entry.lemma} ({self.part_of_speech} #{self.sense_number})"


class LexicalExample(TimeStampedUUIDModel):
    sense = models.ForeignKey(LexicalSense, on_delete=models.CASCADE, related_name="examples")
    sentence = models.TextField()
    translation_vi = models.TextField(blank=True, default="")
    source = models.CharField(max_length=255, blank=True, default="Original English Mastery")
    status = models.CharField(max_length=24, choices=ContentStatus.choices, default=ContentStatus.PUBLISHED)


class PronunciationVariant(TimeStampedUUIDModel):
    entry = models.ForeignKey(LexicalEntry, on_delete=models.CASCADE, related_name="pronunciations")
    sense = models.ForeignKey(LexicalSense, null=True, blank=True, on_delete=models.CASCADE, related_name="pronunciations")
    accent = models.CharField(max_length=32, default="international")
    ipa = models.CharField(max_length=120)
    audio_resource = models.ForeignKey(Resource, null=True, blank=True, on_delete=models.SET_NULL)


class Collocation(TimeStampedUUIDModel):
    sense = models.ForeignKey(LexicalSense, on_delete=models.CASCADE, related_name="collocations")
    phrase = models.CharField(max_length=200)
    pattern = models.CharField(max_length=100, blank=True, default="")
    meaning = models.TextField(blank=True, default="")
    level = models.ForeignKey(CEFRBand, null=True, blank=True, on_delete=models.PROTECT)


class LexicalRelation(TimeStampedUUIDModel):
    class RelationType(models.TextChoices):
        SYNONYM = "synonym", "Synonym"
        ANTONYM = "antonym", "Antonym"
        RELATED = "related", "Related"
        CONFUSED_WITH = "confused_with", "Commonly Confused With"

    source_sense = models.ForeignKey(LexicalSense, on_delete=models.CASCADE, related_name="outgoing_relations")
    target_sense = models.ForeignKey(LexicalSense, on_delete=models.CASCADE, related_name="incoming_relations")
    relation_type = models.CharField(max_length=32, choices=RelationType.choices)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["source_sense", "target_sense", "relation_type"], name="unique_lexical_relation"
            ),
        ]


class WordFamily(TimeStampedUUIDModel):
    root_entry = models.ForeignKey(LexicalEntry, on_delete=models.CASCADE, related_name="family_members")
    member_entry = models.ForeignKey(LexicalEntry, on_delete=models.CASCADE, related_name="family_roots")
    relation_type = models.CharField(max_length=48)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["root_entry", "member_entry", "relation_type"], name="unique_word_family_link"
            ),
        ]


class LearnerLexicalState(TimeStampedUUIDModel):
    class State(models.TextChoices):
        NEW = "new", "New"
        LEARNING = "learning", "Learning"
        REVIEW = "review", "Review"
        KNOWN = "known", "Known"
        SUSPENDED = "suspended", "Suspended"

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="lexical_states")
    sense = models.ForeignKey(LexicalSense, on_delete=models.PROTECT, related_name="learner_states")
    state = models.CharField(max_length=24, choices=State.choices, default=State.NEW, db_index=True)
    recognition_score = models.FloatField(default=0.0)
    recall_score = models.FloatField(default=0.0)
    spelling_score = models.FloatField(default=0.0)
    context_score = models.FloatField(default=0.0)
    interval_days = models.FloatField(default=0.0)
    ease_factor = models.FloatField(default=2.5)
    lapse_count = models.PositiveIntegerField(default=0)
    next_review_at = models.DateTimeField(null=True, blank=True, db_index=True)
    scheduler_version = models.CharField(max_length=32, default="1.0.0")

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["user", "sense"], name="unique_user_lexical_sense"),
        ]
        indexes = [models.Index(fields=["user", "next_review_at"])]


class LexicalReviewEvent(TimeStampedUUIDModel):
    class Mode(models.TextChoices):
        RECOGNITION = "recognition", "Recognition"
        RECALL = "recall", "Active Recall"
        SPELLING = "spelling", "Spelling"
        CLOZE = "cloze", "Cloze / Context"
        COLLOCATION = "collocation", "Collocation Selection"

    lexical_state = models.ForeignKey(
        LearnerLexicalState, on_delete=models.CASCADE, related_name="review_events"
    )
    mode = models.CharField(max_length=24, choices=Mode.choices, default=Mode.RECALL)
    response = models.CharField(max_length=16)  # again, hard, good, easy
    is_correct = models.BooleanField(default=True)
    interval_before = models.FloatField(default=0.0)
    interval_after = models.FloatField(default=1.0)
    reviewed_at = models.DateTimeField(default=timezone.now)

    class Meta:
        ordering = ["-reviewed_at"]
