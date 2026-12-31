from django.urls import include, path
from rest_framework.routers import DefaultRouter

from apps.vocabulary.views import (
    AdminCollocationViewSet,
    AdminLexicalEntryViewSet,
    AdminLexicalSenseViewSet,
    LearnerVocabularyViewSet,
    VocabularyReviewAnswerView,
    VocabularyReviewQueueView,
)

learner_router = DefaultRouter()
learner_router.register("vocabulary/entries", LearnerVocabularyViewSet, basename="vocabulary-entries")

admin_router = DefaultRouter()
admin_router.register("admin/vocabulary/entries", AdminLexicalEntryViewSet, basename="admin-vocab-entries")
admin_router.register("admin/vocabulary/senses", AdminLexicalSenseViewSet, basename="admin-vocab-senses")
admin_router.register("admin/vocabulary/collocations", AdminCollocationViewSet, basename="admin-vocab-collocations")

urlpatterns = [
    path("vocabulary/review/", VocabularyReviewQueueView.as_view(), name="vocabulary-review"),
    path("vocabulary/review/<uuid:sense_id>/answer/", VocabularyReviewAnswerView.as_view(), name="vocabulary-review-answer"),
    path("", include(learner_router.urls)),
    path("", include(admin_router.urls)),
]
