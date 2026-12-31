from django.urls import include, path
from rest_framework.routers import DefaultRouter

from apps.curriculum.views import (
    AdminBandViewSet,
    AdminCompetencyViewSet,
    AdminDomainViewSet,
    AdminLessonBlockDetailView,
    AdminLessonBlockListCreateView,
    AdminLessonVersionDetailView,
    AdminLessonVersionListCreateView,
    AdminLessonViewSet,
    AdminModuleViewSet,
    AdminObjectiveViewSet,
    AdminPrerequisiteViewSet,
    AdminTopicViewSet,
    LearnerBandListView,
    LearnerCompetencyListView,
    LearnerCoverageSummaryView,
    LearnerDomainListView,
    LearnerLessonVersionView,
    LearnerLessonViewSet,
    LearnerModuleViewSet,
    LearnerTopicViewSet,
)

learner_router = DefaultRouter()
learner_router.register("curriculum/topics", LearnerTopicViewSet, basename="curriculum-topics")
learner_router.register("curriculum/modules", LearnerModuleViewSet, basename="curriculum-modules")
learner_router.register("curriculum/lessons", LearnerLessonViewSet, basename="curriculum-lessons")

admin_router = DefaultRouter()
admin_router.register("admin/curriculum/bands", AdminBandViewSet, basename="admin-bands")
admin_router.register("admin/curriculum/domains", AdminDomainViewSet, basename="admin-domains")
admin_router.register("admin/curriculum/competencies", AdminCompetencyViewSet, basename="admin-competencies")
admin_router.register("admin/curriculum/topics", AdminTopicViewSet, basename="admin-topics")
admin_router.register("admin/curriculum/objectives", AdminObjectiveViewSet, basename="admin-objectives")
admin_router.register("admin/curriculum/prerequisites", AdminPrerequisiteViewSet, basename="admin-prerequisites")
admin_router.register("admin/curriculum/modules", AdminModuleViewSet, basename="admin-modules")
admin_router.register("admin/curriculum/lessons", AdminLessonViewSet, basename="admin-lessons")

urlpatterns = [
    path("curriculum/bands/", LearnerBandListView.as_view(), name="curriculum-bands"),
    path("curriculum/domains/", LearnerDomainListView.as_view(), name="curriculum-domains"),
    path("curriculum/competencies/", LearnerCompetencyListView.as_view(), name="curriculum-competencies"),
    path("curriculum/coverage/", LearnerCoverageSummaryView.as_view(), name="curriculum-coverage"),
    path(
        "curriculum/lessons/<uuid:lesson_id>/versions/<int:version_number>/",
        LearnerLessonVersionView.as_view(),
        name="curriculum-lesson-version",
    ),
    path(
        "admin/lessons/<uuid:lesson_id>/versions/",
        AdminLessonVersionListCreateView.as_view(),
        name="admin-lesson-versions",
    ),
    path(
        "admin/lesson-versions/<uuid:version_id>/",
        AdminLessonVersionDetailView.as_view(),
        name="admin-lesson-version-detail",
    ),
    path(
        "admin/lesson-versions/<uuid:version_id>/blocks/",
        AdminLessonBlockListCreateView.as_view(),
        name="admin-lesson-blocks",
    ),
    path(
        "admin/lesson-versions/<uuid:version_id>/blocks/<uuid:block_id>/",
        AdminLessonBlockDetailView.as_view(),
        name="admin-lesson-block-detail",
    ),
    path("", include(learner_router.urls)),
    path("", include(admin_router.urls)),
]
