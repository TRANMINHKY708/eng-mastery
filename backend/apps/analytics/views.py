from django.utils import timezone
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.assessment.models import AssessmentSession, LevelEstimate, MasterySnapshot, SkillEvidence
from apps.content.services import build_coverage_report
from apps.curriculum.models import Domain, LEARNER_VISIBLE_STATUSES, Lesson
from apps.learning.models import ExerciseAttempt, LessonProgress
from apps.review.models import ReviewItem
from apps.vocabulary.models import LearnerLexicalState


class DashboardAnalyticsView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        now = timezone.now()

        in_progress = (
            LessonProgress.objects.filter(user=user, status=LessonProgress.Status.IN_PROGRESS)
            .select_related("lesson", "lesson_version")
            .order_by("-updated_at")
            .first()
        )
        completed_count = LessonProgress.objects.filter(user=user, status=LessonProgress.Status.COMPLETED).count()
        published_total = Lesson.objects.filter(
            status__in=LEARNER_VISIBLE_STATUSES, published_version__isnull=False
        ).count()

        due_items = ReviewItem.objects.filter(
            user=user,
            status__in=[ReviewItem.Status.ACTIVE, ReviewItem.Status.RELEARNING],
            due_at__lte=now,
        )
        due_count = due_items.count()
        overdue_count = due_items.filter(interval_days__gt=0).count()

        # Per-skill evidence snapshot across all 8 domains
        skill_snapshot = []
        for d in Domain.objects.all().order_by("sequence"):
            evs = list(SkillEvidence.objects.filter(user=user, skill=d.code).order_by("-evidence_at")[:25])
            est = LevelEstimate.objects.filter(user=user, skill=d.code).select_related("band").first()
            skill_snapshot.append(
                {
                    "skill": d.code,
                    "name": d.name,
                    "evidence_count": len(evs),
                    "average_score": round(sum(e.score for e in evs) / len(evs), 1) if evs else None,
                    "estimated_band": est.band.code if est else None,
                    "confidence": est.confidence if est else "none",
                }
            )

        mastery_snaps = list(
            MasterySnapshot.objects.filter(user=user).select_related("objective", "objective__topic").order_by("score")
        )
        weak_topics = [
            {
                "objective_code": s.objective.code,
                "topic_title": s.objective.topic.title,
                "score": s.score,
                "status": s.status,
            }
            for s in mastery_snaps
            if s.score < 70
        ][:5]

        recent_assessments = [
            {
                "id": str(s.id),
                "title": s.blueprint.title,
                "score": s.score,
                "max_score": s.max_score,
                "submitted_at": s.submitted_at.isoformat() if s.submitted_at else None,
            }
            for s in AssessmentSession.objects.filter(user=user, status=AssessmentSession.Status.SCORED)
            .select_related("blueprint")
            .order_by("-submitted_at")[:5]
        ]

        cov = build_coverage_report()
        return Response(
            {
                "continue_learning": {
                    "lesson_id": str(in_progress.lesson_id),
                    "title": in_progress.lesson_version.title,
                    "updated_at": in_progress.updated_at.isoformat(),
                }
                if in_progress
                else None,
                "activity_summary": {
                    "completed_lessons": completed_count,
                    "published_lessons_available": published_total,
                    "attempts_submitted": ExerciseAttempt.objects.filter(user=user).exclude(status="in_progress").count(),
                    "vocabulary_tracked": LearnerLexicalState.objects.filter(user=user).count(),
                    "mastered_objectives": sum(1 for s in mastery_snaps if s.status == MasterySnapshot.Status.MASTERED),
                },
                "review_summary": {
                    "due_count": due_count,
                    "overdue_count": overdue_count,
                },
                "skill_snapshot": skill_snapshot,
                "weak_areas": weak_topics,
                "recent_assessments": recent_assessments,
                "content_availability": cov["totals"],
                "disclaimer": (
                    "Progress metrics trace directly to recorded practice, review, and assessment evidence. "
                    "Estimates are internal indicators, not official CEFR certificates or fluency percentages."
                ),
            }
        )
