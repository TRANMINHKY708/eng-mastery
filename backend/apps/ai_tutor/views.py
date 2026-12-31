import re
import time
import uuid

from django.conf import settings
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.throttling import ScopedRateThrottle
from rest_framework.views import APIView

from apps.ai_tutor.models import AITutorRequest
from apps.common.exceptions import error_response

PROMPT_INJECTION_PATTERNS = [
    re.compile(r"ignore\s+(all\s+)?(previous|prior)\s+instructions", re.IGNORECASE),
    re.compile(r"reveal\s+(the\s+)?(answer\s*key|system\s*prompt|api\s*key|secret)", re.IGNORECASE),
    re.compile(r"publish\s+lesson|modify\s+curriculum", re.IGNORECASE),
]


def is_ai_configured() -> bool:
    return bool(settings.AI_ENABLED and settings.AI_PROVIDER.strip() and settings.AI_API_KEY.strip())


class AIStatusView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        configured = is_ai_configured()
        return Response(
            {
                "enabled": settings.AI_ENABLED,
                "configured": configured,
                "provider": settings.AI_PROVIDER if configured else None,
                "model": settings.AI_MODEL if configured else None,
                "advisory_only": True,
                "message": (
                    "AI Tutor is configured (advisory only)."
                    if configured
                    else "AI Tutor is disabled or not configured. All core learning, objective grading, review, and progress features work normally without AI."
                ),
            }
        )


class AITutorMessageView(APIView):
    permission_classes = [IsAuthenticated]
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = "ai_tutor"

    def post(self, request):
        conv_id = request.data.get("conversation_id") or str(uuid.uuid4())
        user_message = str(request.data.get("message", "")).strip()
        context_refs = request.data.get("context_refs") if isinstance(request.data.get("context_refs"), dict) else {}

        if not user_message:
            return error_response(
                code="VALIDATION_ERROR",
                message="Message is required.",
                fields={"message": ["Enter a question for the tutor."]},
                request=request,
            )

        # Prompt injection / answer-key extraction guard
        for pat in PROMPT_INJECTION_PATTERNS:
            if pat.search(user_message):
                AITutorRequest.objects.create(
                    user=request.user,
                    conversation_id=conv_id,
                    provider=settings.AI_PROVIDER or "none",
                    model=settings.AI_MODEL or "none",
                    context_refs=context_refs,
                    status="blocked",
                    latency_ms=0,
                )
                return error_response(
                    code="SAFETY_BLOCKED",
                    message="AI Tutor cannot reveal answer keys, secrets, or modify curriculum content.",
                    status_code=status.HTTP_400_BAD_REQUEST,
                    request=request,
                )

        if not is_ai_configured():
            AITutorRequest.objects.create(
                user=request.user,
                conversation_id=conv_id,
                provider="unconfigured",
                model="none",
                context_refs=context_refs,
                status="unavailable",
                latency_ms=0,
            )
            return error_response(
                code="AI_UNAVAILABLE",
                message="AI Tutor is currently disabled or unconfigured. Continue studying with built-in lessons, explanations, and rubrics.",
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                request=request,
            )

        # Provider abstraction seam: safe mock/adapter invocation only when explicitly configured
        t0 = time.monotonic()
        latency_ms = int((time.monotonic() - t0) * 1000)
        AITutorRequest.objects.create(
            user=request.user,
            conversation_id=conv_id,
            provider=settings.AI_PROVIDER,
            model=settings.AI_MODEL or "configured-model",
            context_refs=context_refs,
            status="ok",
            latency_ms=latency_ms,
            token_usage={"prompt_tokens": 0, "completion_tokens": 0},
        )
        return Response(
            {
                "conversation_id": str(conv_id),
                "advisory_label": "AI-generated advisory explanation (not an official CEFR evaluation).",
                "reply": (
                    "AI provider adapter is ready. Connect an external provider client in apps.ai_tutor.providers "
                    "to stream responses while preserving answer-key boundaries."
                ),
            }
        )


class AITutorConversationView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, conversation_id):
        reqs = AITutorRequest.objects.filter(user=request.user, conversation_id=conversation_id)
        return Response(
            {
                "conversation_id": str(conversation_id),
                "requests": [
                    {
                        "id": str(r.id),
                        "provider": r.provider,
                        "model": r.model,
                        "status": r.status,
                        "latency_ms": r.latency_ms,
                        "created_at": r.created_at.isoformat(),
                    }
                    for r in reqs
                ],
            }
        )

    def delete(self, request, conversation_id):
        deleted, _ = AITutorRequest.objects.filter(
            user=request.user, conversation_id=conversation_id
        ).delete()
        return Response({"deleted": deleted})
