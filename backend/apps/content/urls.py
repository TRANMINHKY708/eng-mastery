from django.urls import path

from apps.content.views import (
    AdminApproveVersionView,
    AdminAuditEventListView,
    AdminCoverageReportView,
    AdminPublishVersionView,
    AdminQualityReportView,
    AdminSubmitReviewView,
    AdminUnpublishVersionView,
    AdminValidateVersionView,
)

urlpatterns = [
    path("admin/lesson-versions/<uuid:version_id>/validate/", AdminValidateVersionView.as_view(), name="admin-version-validate"),
    path("admin/lesson-versions/<uuid:version_id>/submit-review/", AdminSubmitReviewView.as_view(), name="admin-version-submit-review"),
    path("admin/lesson-versions/<uuid:version_id>/approve/", AdminApproveVersionView.as_view(), name="admin-version-approve"),
    path("admin/lesson-versions/<uuid:version_id>/publish/", AdminPublishVersionView.as_view(), name="admin-version-publish"),
    path("admin/lesson-versions/<uuid:version_id>/unpublish/", AdminUnpublishVersionView.as_view(), name="admin-version-unpublish"),
    path("admin/coverage/", AdminCoverageReportView.as_view(), name="admin-coverage"),
    path("admin/quality-report/", AdminQualityReportView.as_view(), name="admin-quality-report"),
    path("admin/audit-events/", AdminAuditEventListView.as_view(), name="admin-audit-events"),
]
