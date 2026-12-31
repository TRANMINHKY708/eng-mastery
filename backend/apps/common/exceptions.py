import uuid
from typing import Any

from rest_framework import exceptions, status
from rest_framework.response import Response
from rest_framework.views import exception_handler

CODE_BY_STATUS = {
    status.HTTP_400_BAD_REQUEST: "VALIDATION_ERROR",
    status.HTTP_401_UNAUTHORIZED: "AUTHENTICATION_REQUIRED",
    status.HTTP_403_FORBIDDEN: "PERMISSION_DENIED",
    status.HTTP_404_NOT_FOUND: "NOT_FOUND",
    status.HTTP_405_METHOD_NOT_ALLOWED: "METHOD_NOT_ALLOWED",
    status.HTTP_409_CONFLICT: "CONFLICT",
    status.HTTP_429_TOO_MANY_REQUESTS: "RATE_LIMITED",
    status.HTTP_503_SERVICE_UNAVAILABLE: "SERVICE_UNAVAILABLE",
}


def custom_exception_handler(exc: Exception, context: dict[str, Any]) -> Response | None:
    response = exception_handler(exc, context)
    if response is None:
        return None

    request = context.get("request")
    request_id = getattr(request, "request_id", None) or str(uuid.uuid4())
    status_code = response.status_code
    code = CODE_BY_STATUS.get(status_code, "API_ERROR")
    message = "The request could not be processed."
    fields: dict[str, list[str]] = {}

    if isinstance(exc, exceptions.ValidationError):
        code = "VALIDATION_ERROR"
        message = "The request is invalid."
        data = response.data
        if isinstance(data, dict):
            for key, val in data.items():
                if isinstance(val, list):
                    fields[key] = [str(v) for v in val]
                else:
                    fields[key] = [str(val)]
        elif isinstance(data, list):
            fields["non_field_errors"] = [str(v) for v in data]
    elif isinstance(response.data, dict) and "detail" in response.data:
        detail = response.data["detail"]
        message = str(detail)
        if hasattr(detail, "code") and detail.code:
            code = str(detail.code).upper()
    elif isinstance(response.data, dict) and "error" in response.data:
        # Already wrapped
        return response

    response.data = {
        "error": {
            "code": code,
            "message": message,
            "fields": fields,
            "request_id": request_id,
        }
    }
    return response


def error_response(
    *,
    code: str,
    message: str,
    status_code: int = status.HTTP_400_BAD_REQUEST,
    fields: dict[str, list[str]] | None = None,
    request=None,
) -> Response:
    request_id = getattr(request, "request_id", None) or str(uuid.uuid4())
    return Response(
        {
            "error": {
                "code": code,
                "message": message,
                "fields": fields or {},
                "request_id": request_id,
            }
        },
        status=status_code,
    )
