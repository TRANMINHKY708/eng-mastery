from rest_framework import serializers

from apps.exercises.grading import validate_question_schema
from apps.exercises.models import Exercise, Question, Rubric, RubricCriterion


class RubricCriterionSerializer(serializers.ModelSerializer):
    class Meta:
        model = RubricCriterion
        fields = ["id", "code", "name", "description", "weight", "max_score", "descriptors", "sequence"]


class RubricSerializer(serializers.ModelSerializer):
    criteria = RubricCriterionSerializer(many=True, read_only=True)

    class Meta:
        model = Rubric
        fields = ["id", "code", "name", "skill", "level", "version", "status", "criteria"]


class LearnerQuestionSerializer(serializers.ModelSerializer):
    """STRICTLY omits answer_key and post-submission explanation to prevent answer leakage."""

    class Meta:
        model = Question
        fields = ["id", "sequence", "question_type", "prompt", "payload", "points", "cognitive_dimension"]
        read_only_fields = fields


class LearnerExerciseListSerializer(serializers.ModelSerializer):
    questions_count = serializers.SerializerMethodField()

    class Meta:
        model = Exercise
        fields = [
            "id",
            "code",
            "exercise_type",
            "title",
            "instructions",
            "sequence",
            "estimated_seconds",
            "difficulty",
            "questions_count",
        ]

    def get_questions_count(self, obj: Exercise) -> int:
        return obj.questions.count()


class LearnerExerciseDetailSerializer(serializers.ModelSerializer):
    questions = LearnerQuestionSerializer(many=True, read_only=True)
    rubric = RubricSerializer(read_only=True)
    band_code = serializers.SerializerMethodField()

    class Meta:
        model = Exercise
        fields = [
            "id",
            "code",
            "lesson_version",
            "topic",
            "band_code",
            "exercise_type",
            "title",
            "instructions",
            "sequence",
            "payload_schema_version",
            "payload",
            "estimated_seconds",
            "difficulty",
            "rubric",
            "questions",
        ]

    def get_band_code(self, obj: Exercise) -> str | None:
        if obj.topic and obj.topic.primary_band:
            return obj.topic.primary_band.code
        if isinstance(obj.payload, dict) and obj.payload.get("level"):
            return str(obj.payload.get("level"))
        return None


# ---------- Admin Serializers (include answer_key & explanation) ----------

class AdminQuestionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Question
        fields = [
            "id",
            "exercise",
            "sequence",
            "question_type",
            "prompt",
            "payload",
            "answer_key",
            "points",
            "explanation",
            "objective",
            "cognitive_dimension",
        ]

    def validate(self, attrs):
        qtype = attrs.get("question_type") or (self.instance.question_type if self.instance else None)
        payload = attrs.get("payload", self.instance.payload if self.instance else {})
        answer_key = attrs.get("answer_key", self.instance.answer_key if self.instance else {})
        errs = validate_question_schema(qtype, payload, answer_key)
        if errs:
            raise serializers.ValidationError({"answer_key": errs})
        return attrs


class AdminExerciseSerializer(serializers.ModelSerializer):
    questions = AdminQuestionSerializer(many=True, read_only=True)

    class Meta:
        model = Exercise
        fields = [
            "id",
            "code",
            "lesson_version",
            "topic",
            "exercise_type",
            "title",
            "instructions",
            "sequence",
            "payload_schema_version",
            "payload",
            "scoring_config",
            "feedback_config",
            "estimated_seconds",
            "difficulty",
            "objectives",
            "rubric",
            "status",
            "questions",
        ]
