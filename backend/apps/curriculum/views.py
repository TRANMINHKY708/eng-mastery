from django.core.exceptions import ValidationError as DjangoValidationError
from django.db.models import Q
from django.shortcuts import get_object_or_404
from rest_framework import status, viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.common.exceptions import error_response
from apps.common.permissions import IsContentEditorOrAdmin
from apps.content.services import build_coverage_report
from apps.curriculum.models import (
    CEFRBand,
    Competency,
    Domain,
    LEARNER_VISIBLE_STATUSES,
    LearningObjective,
    Lesson,
    LessonBlock,
    LessonObjective,
    LessonVersion,
    Module,
    Prerequisite,
    Topic,
    TopicLevelMapping,
)
from apps.curriculum.serializers import (
    CEFRBandSerializer,
    CompetencySerializer,
    DomainSerializer,
    LearnerLessonDetailSerializer,
    LearningObjectiveSerializer,
    LessonBlockSerializer,
    LessonListSerializer,
    LessonVersionSerializer,
    ModuleSerializer,
    PrerequisiteSerializer,
    TopicDetailSerializer,
    TopicListSerializer,
)
from apps.curriculum.services import add_prerequisite, create_new_lesson_version


# ---------- Learner-facing read-only curriculum views ----------

class LearnerBandListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        bands = CEFRBand.objects.all()
        return Response({"results": CEFRBandSerializer(bands, many=True).data})


class LearnerDomainListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        domains = Domain.objects.all()
        return Response({"results": DomainSerializer(domains, many=True).data})


class LearnerCompetencyListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        qs = Competency.objects.select_related("domain", "level").all()
        band = request.query_params.get("band")
        domain = request.query_params.get("domain")
        if band:
            qs = qs.filter(level__code__iexact=band)
        if domain:
            qs = qs.filter(domain__code__iexact=domain)
        return Response({"results": CompetencySerializer(qs, many=True).data})


class LearnerTopicViewSet(viewsets.ReadOnlyModelViewSet):
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        qs = Topic.objects.select_related("primary_domain", "competency").prefetch_related(
            "level_mappings__band", "domain_mappings__domain", "objectives", "lessons", "prerequisite_links__source_topic"
        )
        band = self.request.query_params.get("band")
        domain = self.request.query_params.get("domain")
        topic_status = self.request.query_params.get("status")
        search = self.request.query_params.get("search")
        if band:
            qs = qs.filter(level_mappings__band__code__iexact=band)
        if domain:
            qs = qs.filter(Q(primary_domain__code__iexact=domain) | Q(domain_mappings__domain__code__iexact=domain))
        if topic_status:
            qs = qs.filter(status__iexact=topic_status)
        if search:
            qs = qs.filter(Q(code__icontains=search) | Q(title__icontains=search) | Q(description__icontains=search))
        return qs.order_by("level_mappings__band__sequence", "primary_domain__sequence", "code").distinct()

    def get_serializer_class(self):
        return TopicDetailSerializer if self.action == "retrieve" else TopicListSerializer


class LearnerModuleViewSet(viewsets.ReadOnlyModelViewSet):
    permission_classes = [IsAuthenticated]
    serializer_class = ModuleSerializer

    def get_queryset(self):
        qs = Module.objects.select_related("band").prefetch_related("lessons")
        band = self.request.query_params.get("band")
        if band:
            qs = qs.filter(band__code__iexact=band)
        return qs


class LearnerLessonViewSet(viewsets.ReadOnlyModelViewSet):
    """Strictly returns PUBLISHED/VERIFIED lessons only. Drafts are invisible to learners."""

    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        qs = (
            Lesson.objects.filter(
                status__in=LEARNER_VISIBLE_STATUSES,
                published_version__isnull=False,
                published_version__status__in=LEARNER_VISIBLE_STATUSES,
            )
            .select_related("topic", "topic__primary_domain", "module", "module__band", "published_version")
            .prefetch_related(
                "published_version__blocks__resource",
                "published_version__lesson_objectives__objective",
            )
        )
        module = self.request.query_params.get("module")
        topic = self.request.query_params.get("topic")
        band = self.request.query_params.get("band")
        domain = self.request.query_params.get("domain")
        search = self.request.query_params.get("search")
        if module:
            qs = qs.filter(Q(module__id=module) | Q(module__code__iexact=module))
        if topic:
            qs = qs.filter(Q(topic__id=topic) | Q(topic__code__iexact=topic))
        if band:
            qs = qs.filter(topic__level_mappings__band__code__iexact=band)
        if domain:
            qs = qs.filter(topic__primary_domain__code__iexact=domain)
        if search:
            qs = qs.filter(
                Q(code__icontains=search)
                | Q(published_version__title__icontains=search)
                | Q(topic__title__icontains=search)
            )
        return qs.order_by(
            "module__band__sequence", "topic__primary_domain__sequence", "sequence", "code"
        ).distinct()

    def get_serializer_class(self):
        return LearnerLessonDetailSerializer if self.action == "retrieve" else LessonListSerializer


class LearnerLessonVersionView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, lesson_id, version_number):
        version = get_object_or_404(
            LessonVersion.objects.select_related("lesson").prefetch_related(
                "blocks__resource", "lesson_objectives__objective"
            ),
            lesson_id=lesson_id,
            version_number=version_number,
            status__in=LEARNER_VISIBLE_STATUSES,
        )
        return Response(LessonVersionSerializer(version).data)


class LearnerCoverageSummaryView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response(build_coverage_report())


# ---------- Admin / Content Editor CRUD views ----------

class AdminBandViewSet(viewsets.ModelViewSet):
    permission_classes = [IsContentEditorOrAdmin]
    queryset = CEFRBand.objects.all()
    serializer_class = CEFRBandSerializer


class AdminDomainViewSet(viewsets.ModelViewSet):
    permission_classes = [IsContentEditorOrAdmin]
    queryset = Domain.objects.all()
    serializer_class = DomainSerializer


class AdminCompetencyViewSet(viewsets.ModelViewSet):
    permission_classes = [IsContentEditorOrAdmin]
    queryset = Competency.objects.select_related("domain", "level").all()
    serializer_class = CompetencySerializer


class AdminTopicViewSet(viewsets.ModelViewSet):
    permission_classes = [IsContentEditorOrAdmin]
    queryset = Topic.objects.select_related("primary_domain", "competency").prefetch_related(
        "level_mappings__band", "domain_mappings__domain", "objectives", "lessons", "prerequisite_links__source_topic"
    )
    serializer_class = TopicDetailSerializer

    def create(self, request, *args, **kwargs):
        band_id = request.data.get("band")
        rationale = request.data.get("band_rationale", "")
        response = super().create(request, *args, **kwargs)
        if band_id:
            topic = Topic.objects.get(id=response.data["id"])
            TopicLevelMapping.objects.get_or_create(
                topic=topic,
                band_id=band_id,
                defaults={"rationale": rationale or "Pedagogical level assignment", "is_primary": True},
            )
            response.data = TopicDetailSerializer(topic).data
        return response


class AdminObjectiveViewSet(viewsets.ModelViewSet):
    permission_classes = [IsContentEditorOrAdmin]
    queryset = LearningObjective.objects.select_related("topic").all()
    serializer_class = LearningObjectiveSerializer


class AdminPrerequisiteViewSet(viewsets.ModelViewSet):
    permission_classes = [IsContentEditorOrAdmin]
    queryset = Prerequisite.objects.select_related("source_topic", "target_topic").all()
    serializer_class = PrerequisiteSerializer

    def create(self, request, *args, **kwargs):
        source = get_object_or_404(Topic, id=request.data.get("source_topic"))
        target = get_object_or_404(Topic, id=request.data.get("target_topic"))
        rationale = request.data.get("rationale", "")
        try:
            prereq = add_prerequisite(source, target, rationale=rationale)
        except DjangoValidationError as exc:
            return error_response(
                code="PREREQUISITE_CYCLE_ERROR",
                message="; ".join(exc.messages),
                status_code=status.HTTP_400_BAD_REQUEST,
                request=request,
            )
        return Response(PrerequisiteSerializer(prereq).data, status=status.HTTP_201_CREATED)


class AdminModuleViewSet(viewsets.ModelViewSet):
    permission_classes = [IsContentEditorOrAdmin]
    queryset = Module.objects.select_related("band").prefetch_related("lessons").all()
    serializer_class = ModuleSerializer


class AdminLessonViewSet(viewsets.ModelViewSet):
    permission_classes = [IsContentEditorOrAdmin]
    queryset = Lesson.objects.select_related("topic", "topic__primary_domain", "module", "published_version").all()
    serializer_class = LessonListSerializer


class AdminLessonVersionListCreateView(APIView):
    permission_classes = [IsContentEditorOrAdmin]

    def get(self, request, lesson_id):
        lesson = get_object_or_404(Lesson, id=lesson_id)
        versions = lesson.versions.prefetch_related("blocks__resource", "lesson_objectives__objective").all()
        return Response({"results": LessonVersionSerializer(versions, many=True).data})

    def post(self, request, lesson_id):
        lesson = get_object_or_404(Lesson, id=lesson_id)
        clone_from_id = request.data.get("clone_from")
        clone_from = (
            LessonVersion.objects.filter(id=clone_from_id, lesson=lesson).first()
            if clone_from_id
            else None
        )
        version = create_new_lesson_version(
            lesson,
            author=request.user,
            title=request.data.get("title"),
            summary=request.data.get("summary"),
            language_policy=request.data.get("language_policy"),
            clone_from=clone_from,
        )
        objective_ids = request.data.get("objective_ids") or []
        for oid in objective_ids:
            obj = LearningObjective.objects.filter(id=oid).first()
            if obj:
                LessonObjective.objects.get_or_create(lesson_version=version, objective=obj)
        return Response(LessonVersionSerializer(version).data, status=status.HTTP_201_CREATED)


class AdminLessonVersionDetailView(APIView):
    permission_classes = [IsContentEditorOrAdmin]

    def get(self, request, version_id):
        version = get_object_or_404(
            LessonVersion.objects.prefetch_related("blocks__resource", "lesson_objectives__objective"),
            id=version_id,
        )
        return Response(LessonVersionSerializer(version).data)

    def patch(self, request, version_id):
        version = get_object_or_404(LessonVersion, id=version_id)
        if version.is_immutable:
            return error_response(
                code="VERSION_IMMUTABLE",
                message="Published lesson versions are immutable. Create a new version instead.",
                status_code=status.HTTP_409_CONFLICT,
                request=request,
            )
        serializer = LessonVersionSerializer(version, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        if "objective_ids" in request.data and isinstance(request.data["objective_ids"], list):
            version.lesson_objectives.all().delete()
            for oid in request.data["objective_ids"]:
                obj = LearningObjective.objects.filter(id=oid).first()
                if obj:
                    LessonObjective.objects.get_or_create(lesson_version=version, objective=obj)
        return Response(LessonVersionSerializer(version).data)


class AdminLessonBlockListCreateView(APIView):
    permission_classes = [IsContentEditorOrAdmin]

    def get(self, request, version_id):
        version = get_object_or_404(LessonVersion, id=version_id)
        return Response({"results": LessonBlockSerializer(version.blocks.all(), many=True).data})

    def post(self, request, version_id):
        version = get_object_or_404(LessonVersion, id=version_id)
        if version.is_immutable:
            return error_response(
                code="VERSION_IMMUTABLE",
                message="Cannot add blocks to a published lesson version.",
                status_code=status.HTTP_409_CONFLICT,
                request=request,
            )
        serializer = LessonBlockSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        block = serializer.save(lesson_version=version)
        return Response(LessonBlockSerializer(block).data, status=status.HTTP_201_CREATED)


class AdminLessonBlockDetailView(APIView):
    permission_classes = [IsContentEditorOrAdmin]

    def patch(self, request, version_id, block_id):
        block = get_object_or_404(LessonBlock, id=block_id, lesson_version_id=version_id)
        if block.lesson_version.is_immutable:
            return error_response(
                code="VERSION_IMMUTABLE",
                message="Cannot modify blocks of a published lesson version.",
                status_code=status.HTTP_409_CONFLICT,
                request=request,
            )
        serializer = LessonBlockSerializer(block, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def delete(self, request, version_id, block_id):
        block = get_object_or_404(LessonBlock, id=block_id, lesson_version_id=version_id)
        if block.lesson_version.is_immutable:
            return error_response(
                code="VERSION_IMMUTABLE",
                message="Cannot delete blocks of a published lesson version.",
                status_code=status.HTTP_409_CONFLICT,
                request=request,
            )
        block.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
