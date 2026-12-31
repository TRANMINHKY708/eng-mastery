from typing import Any

from apps.common.models import AuditEvent


def log_audit_event(
    *,
    actor=None,
    action: str,
    object_type: str,
    object_id: str = "",
    metadata: dict[str, Any] | None = None,
) -> AuditEvent:
    return AuditEvent.objects.create(
        actor=actor if (actor and getattr(actor, "is_authenticated", False)) else None,
        action=action,
        object_type=object_type,
        object_id=str(object_id),
        metadata=metadata or {},
    )
