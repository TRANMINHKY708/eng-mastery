from django.conf import settings
from django.db import models

from apps.common.models import TimeStampedUUIDModel


class AIProviderConfig(TimeStampedUUIDModel):
    provider = models.CharField(max_length=64, unique=True)
    enabled = models.BooleanField(default=False)
    # NEVER store raw secrets; store environment variable reference name only!
    secret_reference = models.CharField(max_length=120, default="AI_API_KEY")
    model = models.CharField(max_length=120, blank=True, default="")
    limits = models.JSONField(default=dict, blank=True)

    def __str__(self) -> str:
        return f"{self.provider} ({'enabled' if self.enabled else 'disabled'})"


class AITutorRequest(TimeStampedUUIDModel):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="ai_requests")
    conversation_id = models.UUIDField(db_index=True)
    provider = models.CharField(max_length=64, blank=True, default="")
    model = models.CharField(max_length=120, blank=True, default="")
    prompt_version = models.CharField(max_length=32, default="1.0.0")
    context_refs = models.JSONField(default=dict, blank=True)
    status = models.CharField(max_length=32, db_index=True)  # unavailable, blocked, ok, error
    latency_ms = models.PositiveIntegerField(default=0)
    token_usage = models.JSONField(default=dict, blank=True)

    class Meta:
        ordering = ["-created_at"]
