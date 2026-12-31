from django.db import models

from apps.common.models import TimeStampedUUIDModel
from apps.curriculum.models import CEFRBand, ContentStatus, LearningObjective, LessonVersion, Topic


class ExerciseType(models.TextChoices):
    SINGLE_CHOICE = "single_choice", "Single Choice"
    MULTI_SELECT = "multi_select", "Multiple Select"
    TRUE_FALSE = "true_false", "True / False"
    FILL_BLANK = "fill_blank", "Fill in the Blank"
    MATCHING = "matching", "Matching"
    ORDERING = "ordering", "Ordering / Reordering"
    CATEGORIZATION = "categorization", "Categorization"
    ERROR_CORRECTION = "error_correction", "Error Correction"
    SHORT_ANSWER = "short_answer", "Short Answer"
    DICTATION = "dictation", "Dictation"
    LISTENING_COMPREHENSION = "listening_comprehension", "Listening Comprehension"
    READING_COMPREHENSION = "reading_comprehension", "Reading Comprehension"
    WRITING_RESPONSE = "writing_response", "Writing Response"
    SPEAKING_RESPONSE = "speaking_response", "Speaking Response"
    PRONUNCIATION_RECORDING = "pronunciation_recording", "Pronunciation Recording"
    ROLE_PLAY = "role_play", "Role-Play / Communication Scenario"
    SUMMARY = "summary", "Summary"
    PARAPHRASE = "paraphrase", "Paraphrase"


OBJECTIVE_EXERCISE_TYPES = {
    ExerciseType.SINGLE_CHOICE,
    ExerciseType.MULTI_SELECT,
    ExerciseType.TRUE_FALSE,
    ExerciseType.FILL_BLANK,
    ExerciseType.MATCHING,
    ExerciseType.ORDERING,
    ExerciseType.CATEGORIZATION,
    ExerciseType.ERROR_CORRECTION,
    ExerciseType.SHORT_ANSWER,
    ExerciseType.DICTATION,
    ExerciseType.LISTENING_COMPREHENSION,
    ExerciseType.READING_COMPREHENSION,
}

PRODUCTIVE_EXERCISE_TYPES = {
    ExerciseType.WRITING_RESPONSE,
    ExerciseType.SPEAKING_RESPONSE,
    ExerciseType.PRONUNCIATION_RECORDING,
    ExerciseType.ROLE_PLAY,
    ExerciseType.SUMMARY,
    ExerciseType.PARAPHRASE,
}


class Rubric(TimeStampedUUIDModel):
    code = models.CharField(max_length=64, db_index=True)
    name = models.CharField(max_length=255)
    skill = models.CharField(max_length=32, db_index=True)
    level = models.ForeignKey(CEFRBand, null=True, blank=True, on_delete=models.PROTECT)
    version = models.PositiveIntegerField(default=1)
    status = models.CharField(max_length=24, choices=ContentStatus.choices, default=ContentStatus.PUBLISHED)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["code", "version"], name="unique_rubric_code_version"),
        ]
        ordering = ["code", "-version"]

    def __str__(self) -> str:
        return f"{self.code} v{self.version}"


class RubricCriterion(TimeStampedUUIDModel):
    rubric = models.ForeignKey(Rubric, on_delete=models.CASCADE, related_name="criteria")
    code = models.CharField(max_length=64)
    name = models.CharField(max_length=120)
    description = models.TextField(blank=True, default="")
    weight = models.FloatField(default=1.0)
    max_score = models.PositiveSmallIntegerField(default=5)
    descriptors = models.JSONField(default=dict, blank=True)
    sequence = models.PositiveSmallIntegerField(default=1)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["rubric", "code"], name="unique_rubric_criterion"),
            models.CheckConstraint(condition=models.Q(weight__gt=0), name="rubric_weight_positive"),
        ]
        ordering = ["rubric", "sequence"]


class Exercise(TimeStampedUUIDModel):
    code = models.CharField(max_length=80, unique=True, db_index=True)
    lesson_version = models.ForeignKey(
        LessonVersion, null=True, blank=True, on_delete=models.PROTECT, related_name="exercises"
    )
    topic = models.ForeignKey(
        Topic, null=True, blank=True, on_delete=models.PROTECT, related_name="exercises"
    )
    exercise_type = models.CharField(max_length=32, choices=ExerciseType.choices, db_index=True)
    title = models.CharField(max_length=255)
    instructions = models.TextField(blank=True, default="")
    sequence = models.PositiveSmallIntegerField(default=1)
    payload_schema_version = models.CharField(max_length=16, default="1.0")
    payload = models.JSONField(default=dict, blank=True)
    scoring_config = models.JSONField(default=dict, blank=True)
    feedback_config = models.JSONField(default=dict, blank=True)
    estimated_seconds = models.PositiveIntegerField(default=120)
    difficulty = models.PositiveSmallIntegerField(default=2)
    objectives = models.ManyToManyField(LearningObjective, blank=True, related_name="exercises")
    rubric = models.ForeignKey(Rubric, null=True, blank=True, on_delete=models.PROTECT)
    status = models.CharField(
        max_length=24, choices=ContentStatus.choices, default=ContentStatus.PUBLISHED, db_index=True
    )

    class Meta:
        ordering = ["sequence", "code"]

    def __str__(self) -> str:
        return f"{self.code} ({self.exercise_type})"


class Question(TimeStampedUUIDModel):
    exercise = models.ForeignKey(Exercise, on_delete=models.CASCADE, related_name="questions")
    sequence = models.PositiveSmallIntegerField(default=1)
    question_type = models.CharField(max_length=32, choices=ExerciseType.choices)
    prompt = models.TextField()
    payload = models.JSONField(default=dict, blank=True)
    # SERVER-ONLY: Never expose answer_key in learner GET serializers!
    answer_key = models.JSONField(default=dict, blank=True)
    points = models.FloatField(default=1.0)
    explanation = models.TextField(blank=True, default="")
    objective = models.ForeignKey(
        LearningObjective, null=True, blank=True, on_delete=models.SET_NULL, related_name="questions"
    )
    cognitive_dimension = models.CharField(
        max_length=1,
        choices=[("R", "Recognition"), ("U", "Understanding"), ("A", "Application"), ("T", "Retention")],
        default="U",
    )

    class Meta:
        ordering = ["exercise", "sequence"]
        constraints = [
            models.CheckConstraint(condition=models.Q(points__gt=0), name="question_points_positive"),
        ]

    def __str__(self) -> str:
        return f"{self.exercise.code}#Q{self.sequence}"
