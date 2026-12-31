from django.core.exceptions import ValidationError as DjangoValidationError
from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.common.exceptions import error_response
from apps.common.models import AuditEvent
from apps.common.permissions import IsAdminRole, IsContentEditorOrAdmin
from apps.content.services import (
    approve_version,
    build_coverage_report,
    build_quality_report,
    publish_version,
    submit_for_review,
    unpublish_version,
    validate_lesson_version,
)
from apps.curriculum.models import LessonVersion
from apps.curriculum.serializers import LessonVersionSerializer


class AdminValidateVersionView(APIView):
    permission_classes = [IsContentEditorOrAdmin]

    def post(self, request, version_id):
        version = get_object_or_404(LessonVersion, id=version_id)
        return Response(validate_lesson_version(version))


class AdminSubmitReviewView(APIView):
    permission_classes = [IsContentEditorOrAdmin]

    def post(self, request, version_id):
        version = get_object_or_404(LessonVersion, id=version_id)
        try:
            updated = submit_for_review(version, request.user)
        except DjangoValidationError as exc:
            return error_response(
                code="WORKFLOW_ERROR",
                message="; ".join(exc.messages),
                status_code=status.HTTP_400_BAD_REQUEST,
                request=request,
            )
        return Response(LessonVersionSerializer(updated).data)


class AdminApproveVersionView(APIView):
    permission_classes = [IsAdminRole]

    def post(self, request, version_id):
        version = get_object_or_404(LessonVersion, id=version_id)
        try:
            updated = approve_version(
                version,
                reviewer=request.user,
                comments=request.data.get("comments", ""),
                checklist=request.data.get("checklist", {}),
            )
        except DjangoValidationError as exc:
            return error_response(
                code="WORKFLOW_ERROR",
                message="; ".join(exc.messages),
                status_code=status.HTTP_400_BAD_REQUEST,
                request=request,
            )
        return Response(LessonVersionSerializer(updated).data)


class AdminPublishVersionView(APIView):
    permission_classes = [IsAdminRole]

    def post(self, request, version_id):
        version = get_object_or_404(LessonVersion, id=version_id)
        try:
            updated = publish_version(version, actor=request.user)
        except DjangoValidationError as exc:
            return error_response(
                code="WORKFLOW_ERROR",
                message="; ".join(exc.messages),
                status_code=status.HTTP_400_BAD_REQUEST,
                request=request,
            )
        return Response(LessonVersionSerializer(updated).data)


class AdminUnpublishVersionView(APIView):
    permission_classes = [IsAdminRole]

    def post(self, request, version_id):
        version = get_object_or_404(LessonVersion, id=version_id)
        rollback_id = request.data.get("rollback_version_id")
        rollback_version = (
            LessonVersion.objects.filter(id=rollback_id, lesson=version.lesson).first()
            if rollback_id
            else None
        )
        lesson = unpublish_version(version, actor=request.user, rollback_version=rollback_version)
        return Response(
            {
                "lesson_id": str(lesson.id),
                "lesson_status": lesson.status,
                "published_version": str(lesson.published_version_id) if lesson.published_version_id else None,
            }
        )


class AdminCoverageReportView(APIView):
    permission_classes = [IsContentEditorOrAdmin]

    def get(self, request):
        return Response(build_coverage_report())


class AdminQualityReportView(APIView):
    permission_classes = [IsContentEditorOrAdmin]

    def get(self, request):
        return Response(build_quality_report())


class AdminAuditEventListView(APIView):
    permission_classes = [IsAdminRole]

    def get(self, request):
        events = AuditEvent.objects.select_related("actor").all()[:100]
        return Response(
            {
                "results": [
                    {
                        "id": str(e.id),
                        "actor": e.actor.username if e.actor else None,
                        "action": e.action,
                        "object_type": e.object_type,
                        "object_id": e.object_id,
                        "metadata": e.metadata,
                        "created_at": e.created_at.isoformat(),
                    }
                    for e in events
                ]
            }
        )
