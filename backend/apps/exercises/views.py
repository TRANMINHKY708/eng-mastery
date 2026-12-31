from django.shortcuts import get_object_or_404
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.common.permissions import IsContentEditorOrAdmin
from apps.curriculum.models import LEARNER_VISIBLE_STATUSES
from apps.exercises.models import Exercise, Question, Rubric
from apps.exercises.serializers import (
    AdminExerciseSerializer,
    AdminQuestionSerializer,
    LearnerExerciseDetailSerializer,
    RubricSerializer,
)


class LearnerExerciseDetailView(APIView):
    """Returns learner-safe exercise payload with ZERO answer keys or explanations."""

    permission_classes = [IsAuthenticated]

    def get(self, request, exercise_id):
        exercise = get_object_or_404(
            Exercise.objects.select_related("rubric").prefetch_related("questions", "rubric__criteria"),
            id=exercise_id,
            status__in=LEARNER_VISIBLE_STATUSES,
        )
        return Response(LearnerExerciseDetailSerializer(exercise).data)


class AdminExerciseViewSet(viewsets.ModelViewSet):
    permission_classes = [IsContentEditorOrAdmin]
    queryset = Exercise.objects.prefetch_related("questions", "objectives").all()
    serializer_class = AdminExerciseSerializer


class AdminQuestionViewSet(viewsets.ModelViewSet):
    permission_classes = [IsContentEditorOrAdmin]
    queryset = Question.objects.select_related("exercise").all()
    serializer_class = AdminQuestionSerializer


class AdminRubricViewSet(viewsets.ModelViewSet):
    permission_classes = [IsContentEditorOrAdmin]
    queryset = Rubric.objects.prefetch_related("criteria").all()
    serializer_class = RubricSerializer
