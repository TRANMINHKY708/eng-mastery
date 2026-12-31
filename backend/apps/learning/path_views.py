from django.db import transaction
from django.shortcuts import get_object_or_404
from django.utils import timezone
from rest_framework import serializers, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.assessment.models import LevelEstimate, MasterySnapshot, SkillEvidence
from apps.curriculum.models import CEFRBand, Domain, LEARNER_VISIBLE_STATUSES, Lesson, Prerequisite, Topic
from apps.learning.models import LearningPath, LessonProgress, PathItem
from apps.review.models import ReviewItem


class PathItemSerializer(serializers.ModelSerializer):
    lesson_code = serializers.CharField(source="lesson.code", read_only=True, allow_null=True)
    lesson_title = serializers.SerializerMethodField()
    module_code = serializers.CharField(source="module.code", read_only=True, allow_null=True)
    band_code = serializers.SerializerMethodField()
    domain_code = serializers.SerializerMethodField()
    estimated_minutes = serializers.SerializerMethodField()

    class Meta:
        model = PathItem
        fields = [
            "id",
            "module",
            "module_code",
            "lesson",
            "lesson_code",
            "lesson_title",
            "band_code",
            "domain_code",
            "estimated_minutes",
            "sequence",
            "state",
            "unlock_reason",
        ]

    def get_lesson_title(self, obj: PathItem) -> str | None:
        if obj.lesson and obj.lesson.published_version:
            return obj.lesson.published_version.title
        return obj.module.title if obj.module else None

    def get_band_code(self, obj: PathItem) -> str | None:
        if obj.module:
            return obj.module.band.code
        return None

    def get_domain_code(self, obj: PathItem) -> str | None:
        if obj.lesson and obj.lesson.topic_id:
            return obj.lesson.topic.primary_domain.code
        return None

    def get_estimated_minutes(self, obj: PathItem) -> int | None:
        return obj.lesson.estimated_minutes if obj.lesson else None


class LearningPathSerializer(serializers.ModelSerializer):
    starting_band_code = serializers.CharField(source="starting_band.code", read_only=True)
    items = PathItemSerializer(many=True, read_only=True)

    class Meta:
        model = LearningPath
        fields = ["id", "path_type", "starting_band", "starting_band_code", "status", "created_at", "items"]


def _generate_path_items(path: LearningPath, user) -> None:
    completed_topic_ids = set(
        LessonProgress.objects.filter(user=user, status=LessonProgress.Status.COMPLETED)
        .values_list("lesson__topic_id", flat=True)
    )
    completed_lesson_ids = set(
        LessonProgress.objects.filter(user=user, status=LessonProgress.Status.COMPLETED)
        .values_list("lesson_id", flat=True)
    )
    in_progress_lesson_ids = set(
        LessonProgress.objects.filter(user=user, status=LessonProgress.Status.IN_PROGRESS)
        .values_list("lesson_id", flat=True)
    )

    bands = list(CEFRBand.objects.filter(sequence__gte=path.starting_band.sequence).order_by("sequence"))
    seq = 1
    first_recommended_set = False

    for band in bands:
        lessons = list(
            Lesson.objects.filter(
                status__in=LEARNER_VISIBLE_STATUSES,
                published_version__isnull=False,
                topic__level_mappings__band=band,
                topic__level_mappings__is_primary=True,
            )
            .select_related("topic", "topic__primary_domain", "module", "published_version")
            .order_by("topic__primary_domain__sequence", "sequence", "code")
            .distinct()
        )
        for lesson in lessons:
            prereq_topic_ids = set(
                Prerequisite.objects.filter(target_topic=lesson.topic).values_list("source_topic_id", flat=True)
            )
            # Only lock if prerequisite topic itself has a published lesson not yet completed
            published_prereq_topics = set(
                Lesson.objects.filter(
                    topic_id__in=prereq_topic_ids, published_version__isnull=False
                ).values_list("topic_id", flat=True)
            )
            unmet = published_prereq_topics - completed_topic_ids

            if lesson.id in completed_lesson_ids:
                state = PathItem.State.COMPLETED
                reason = "Completed"
            elif lesson.id in in_progress_lesson_ids:
                state = PathItem.State.IN_PROGRESS
                reason = "Continue where you left off"
            elif unmet:
                state = PathItem.State.LOCKED
                missing_codes = list(Topic.objects.filter(id__in=unmet).values_list("code", flat=True))
                reason = f"Requires prerequisite: {', '.join(missing_codes)}"
            elif not first_recommended_set:
                state = PathItem.State.RECOMMENDED
                reason = "Next recommended step on your path"
                first_recommended_set = True
            else:
                state = PathItem.State.AVAILABLE
                reason = "Prerequisites satisfied"

            PathItem.objects.create(
                path=path,
                module=lesson.module,
                lesson=lesson,
                sequence=seq,
                state=state,
                unlock_reason=reason,
            )
            seq += 1


class LearningPathCreateView(APIView):
    permission_classes = [IsAuthenticated]

    @transaction.atomic
    def post(self, request):
        path_type = request.data.get("path_type", LearningPath.PathType.ZERO_START)
        band_code = request.data.get("starting_band_code", "Pre-A1")
        band = CEFRBand.objects.filter(code__iexact=band_code).first() or CEFRBand.objects.order_by("sequence").first()
        if not band:
            return Response({"detail": "Curriculum bands not seeded yet."}, status=status.HTTP_400_BAD_REQUEST)

        LearningPath.objects.filter(user=request.user, status="active").update(status="archived")
        path = LearningPath.objects.create(
            user=request.user,
            path_type=path_type,
            starting_band=band,
            status="active",
        )
        _generate_path_items(path, request.user)
        return Response(LearningPathSerializer(path).data, status=status.HTTP_201_CREATED)


class LearningPathCurrentView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        path = (
            LearningPath.objects.filter(user=request.user, status="active")
            .select_related("starting_band")
            .prefetch_related(
                "items__lesson__published_version",
                "items__lesson__topic__primary_domain",
                "items__module__band",
            )
            .first()
        )
        if not path:
            # Auto-initialize Zero-Start path on first visit so zero-start always works smoothly
            band = CEFRBand.objects.filter(code="Pre-A1").first() or CEFRBand.objects.order_by("sequence").first()
            if not band:
                return Response({"path": None, "items": []})
            path = LearningPath.objects.create(
                user=request.user, path_type=LearningPath.PathType.ZERO_START, starting_band=band, status="active"
            )
            _generate_path_items(path, request.user)
        else:
            # Refresh states cleanly to reflect latest completions/prereqs
            path.items.all().delete()
            _generate_path_items(path, request.user)
        return Response(LearningPathSerializer(path).data)


class LearningPathUpdateView(APIView):
    permission_classes = [IsAuthenticated]

    @transaction.atomic
    def patch(self, request, path_id):
        path = get_object_or_404(LearningPath, id=path_id, user=request.user)
        band_code = request.data.get("starting_band_code")
        if band_code:
            band = CEFRBand.objects.filter(code__iexact=band_code).first()
            if band:
                path.starting_band = band
        if "path_type" in request.data:
            path.path_type = request.data["path_type"]
        path.save()
        path.items.all().delete()
        _generate_path_items(path, request.user)
        return Response(LearningPathSerializer(path).data)


class LearningNextActionView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        now = timezone.now()
        due_reviews = ReviewItem.objects.filter(
            user=request.user,
            status__in=[ReviewItem.Status.ACTIVE, ReviewItem.Status.RELEARNING],
            due_at__lte=now,
        ).count()

        in_progress = (
            LessonProgress.objects.filter(user=request.user, status=LessonProgress.Status.IN_PROGRESS)
            .select_related("lesson", "lesson_version")
            .order_by("-updated_at")
            .first()
        )
        if in_progress:
            return Response(
                {
                    "action_type": "resume_lesson",
                    "title": f"Continue: {in_progress.lesson_version.title}",
                    "target_url": f"/lessons/{in_progress.lesson_id}",
                    "reason": "You have an in-progress lesson saved for resume.",
                    "due_reviews_count": due_reviews,
                }
            )
        if due_reviews > 0:
            return Response(
                {
                    "action_type": "review_queue",
                    "title": f"Review {due_reviews} due item(s)",
                    "target_url": "/review",
                    "reason": "Spaced retrieval strengthens retention before learning new concepts.",
                    "due_reviews_count": due_reviews,
                }
            )

        completed_ids = set(
            LessonProgress.objects.filter(user=request.user, status=LessonProgress.Status.COMPLETED)
            .values_list("lesson_id", flat=True)
        )
        next_lesson = (
            Lesson.objects.filter(status__in=LEARNER_VISIBLE_STATUSES, published_version__isnull=False)
            .exclude(id__in=completed_ids)
            .select_related("published_version")
            .order_by("topic__level_mappings__band__sequence", "sequence")
            .first()
        )
        if next_lesson:
            return Response(
                {
                    "action_type": "start_lesson",
                    "title": f"Start: {next_lesson.published_version.title}",
                    "target_url": f"/lessons/{next_lesson.id}",
                    "reason": "Next available published lesson on your path.",
                    "due_reviews_count": due_reviews,
                }
            )
        return Response(
            {
                "action_type": "practice_skills",
                "title": "Practice Vocabulary & Core Skills",
                "target_url": "/vocabulary",
                "reason": "Reinforce published topics with vocabulary, listening, reading, and writing practice.",
                "due_reviews_count": due_reviews,
            }
        )


class LearningProgressOverviewView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        total_published = Lesson.objects.filter(
            status__in=LEARNER_VISIBLE_STATUSES, published_version__isnull=False
        ).count()
        completed_lessons = LessonProgress.objects.filter(
            user=user, status=LessonProgress.Status.COMPLETED
        ).count()
        in_progress_lessons = LessonProgress.objects.filter(
            user=user, status=LessonProgress.Status.IN_PROGRESS
        ).count()
        mastered_objectives = MasterySnapshot.objects.filter(
            user=user, status=MasterySnapshot.Status.MASTERED
        ).count()
        tracked_objectives = MasterySnapshot.objects.filter(user=user).count()
        due_reviews = ReviewItem.objects.filter(
            user=user,
            status__in=[ReviewItem.Status.ACTIVE, ReviewItem.Status.RELEARNING],
            due_at__lte=timezone.now(),
        ).count()

        return Response(
            {
                "completion": {
                    "completed_lessons": completed_lessons,
                    "in_progress_lessons": in_progress_lessons,
                    "published_lessons_available": total_published,
                },
                "mastery": {
                    "mastered_objectives": mastered_objectives,
                    "tracked_objectives": tracked_objectives,
                    "model_version": "1.0.0",
                    "formula": "M = 0.15R + 0.25U + 0.35A + 0.25T (Mastered >= 85, each >= 70, >= 2 sessions)",
                },
                "retention": {
                    "due_reviews": due_reviews,
                },
                "disclaimer": "Completion and Mastery are tracked separately. Scores are internal learning estimates, not official CEFR certificates.",
            }
        )


class LearningSkillProgressView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        domains = list(Domain.objects.all().order_by("sequence"))
        results = []
        for d in domains:
            evs = list(SkillEvidence.objects.filter(user=user, skill=d.code).order_by("-evidence_at")[:30])
            latest_est = LevelEstimate.objects.filter(user=user, skill=d.code).select_related("band").first()
            avg_score = round(sum(e.score for e in evs) / len(evs), 1) if evs else None
            results.append(
                {
                    "skill": d.code,
                    "name": d.name,
                    "evidence_count": len(evs),
                    "average_score": avg_score,
                    "estimated_band": latest_est.band.code if latest_est else None,
                    "confidence": latest_est.confidence if latest_est else "none",
                    "limitations": "Internal evidence indicator; not an official CEFR score.",
                }
            )
        return Response({"results": results})


class LearningTopicProgressView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        snaps = (
            MasterySnapshot.objects.filter(user=request.user)
            .select_related("objective", "objective__topic", "objective__topic__primary_domain")
            .order_by("score")
        )
        items = [
            {
                "objective_id": str(s.objective_id),
                "objective_code": s.objective.code,
                "statement": s.objective.statement,
                "topic_code": s.objective.topic.code,
                "topic_title": s.objective.topic.title,
                "domain_code": s.objective.topic.primary_domain.code,
                "r_score": s.r_score,
                "u_score": s.u_score,
                "a_score": s.a_score,
                "t_score": s.t_score,
                "mastery_score": s.score,
                "status": s.status,
                "evidence_count": s.evidence_count,
                "distinct_sessions": s.distinct_sessions,
                "model_version": s.model_version,
            }
            for s in snaps
        ]
        weak_areas = [i for i in items if i["mastery_score"] < 70]
        strong_areas = [i for i in items if i["mastery_score"] >= 85]
        return Response({"results": items, "weak_areas": weak_areas, "strong_areas": strong_areas})
