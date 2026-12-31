from django.urls import include, path
from rest_framework.routers import DefaultRouter

from apps.exercises.views import (
    AdminExerciseViewSet,
    AdminQuestionViewSet,
    AdminRubricViewSet,
    LearnerExerciseDetailView,
)

admin_router = DefaultRouter()
admin_router.register("admin/exercises", AdminExerciseViewSet, basename="admin-exercises")
admin_router.register("admin/questions", AdminQuestionViewSet, basename="admin-questions")
admin_router.register("admin/rubrics", AdminRubricViewSet, basename="admin-rubrics")

urlpatterns = [
    path("exercises/<uuid:exercise_id>/", LearnerExerciseDetailView.as_view(), name="learner-exercise-detail"),
    path("", include(admin_router.urls)),
]
