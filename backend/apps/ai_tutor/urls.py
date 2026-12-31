from django.urls import path

from apps.ai_tutor.views import AIStatusView, AITutorConversationView, AITutorMessageView

urlpatterns = [
    path("ai/status/", AIStatusView.as_view(), name="ai-status"),
    path("ai/tutor/messages/", AITutorMessageView.as_view(), name="ai-tutor-messages"),
    path("ai/tutor/conversations/<uuid:conversation_id>/", AITutorConversationView.as_view(), name="ai-tutor-conversation"),
]
