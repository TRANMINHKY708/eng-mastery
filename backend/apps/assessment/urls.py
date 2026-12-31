from django.urls import path

from apps.assessment.views import (
    AssessmentAvailableListView,
    AssessmentSessionCreateView,
    AssessmentSessionDetailView,
    AssessmentSessionResponseView,
    AssessmentSessionResultView,
    AssessmentSessionSubmitView,
    PlacementRecommendationView,
)

urlpatterns = [
    path("assessments/available/", AssessmentAvailableListView.as_view(), name="assessments-available"),
    path("assessments/sessions/", AssessmentSessionCreateView.as_view(), name="assessment-sessions-create"),
    path("assessments/sessions/<uuid:session_id>/", AssessmentSessionDetailView.as_view(), name="assessment-session-detail"),
    path("assessments/sessions/<uuid:session_id>/responses/", AssessmentSessionResponseView.as_view(), name="assessment-session-responses"),
    path("assessments/sessions/<uuid:session_id>/submit/", AssessmentSessionSubmitView.as_view(), name="assessment-session-submit"),
    path("assessments/sessions/<uuid:session_id>/result/", AssessmentSessionResultView.as_view(), name="assessment-session-result"),
    path("assessments/placement/recommendation/", PlacementRecommendationView.as_view(), name="assessment-placement-rec"),
]
