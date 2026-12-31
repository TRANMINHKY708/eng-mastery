from django.db import transaction
from django.db.models import Max
from django.shortcuts import get_object_or_404
from django.utils import timezone
from rest_framework import serializers, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.common.exceptions import error_response
from apps.curriculum.models import LEARNER_VISIBLE_STATUSES, Lesson, LessonBlock
from apps.exercises.grading import GRADER_VERSION, grade_question
from apps.exercises.models import Exercise, OBJECTIVE_EXERCISE_TYPES
from apps.learning.models import (
    AnswerResponse,
    Bookmark,
    ExerciseAttempt,
    LearnerNote,
    LessonProgress,
    SectionProgress,
)


class LessonProgressSerializer(serializers.ModelSerializer):
    lesson_code = serializers.CharField(source="lesson.code", read_only=True)
    version_number = serializers.IntegerField(source="lesson_version.version_number", read_only=True)

    class Meta:
        model = LessonProgress
        fields = [
            "id",
            "lesson",
            "lesson_code",
            "lesson_version",
            "version_number",
            "status",
            "started_at",
            "completed_at",
            "last_position",
            "updated_at",
        ]


class AnswerResponseSerializer(serializers.ModelSerializer):
    question_prompt = serializers.CharField(source="question.prompt", read_only=True)
    question_type = serializers.CharField(source="question.question_type", read_only=True)

    class Meta:
        model = AnswerResponse
        fields = [
            "id",
            "question",
            "question_prompt",
            "question_type",
            "response",
            "awarded_points",
            "is_correct",
            "feedback",
        ]


class ExerciseAttemptSerializer(serializers.ModelSerializer):
    responses = AnswerResponseSerializer(many=True, read_only=True)
    exercise_code = serializers.CharField(source="exercise.code", read_only=True)

    class Meta:
        model = ExerciseAttempt
        fields = [
            "id",
            "exercise",
            "exercise_code",
            "lesson_version",
            "attempt_number",
            "status",
            "started_at",
            "submitted_at",
            "score",
            "max_score",
            "grader_version",
            "rubric",
            "feedback",
            "responses",
        ]


class LessonStartView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, lesson_id):
        lesson = get_object_or_404(
            Lesson.objects.select_related("published_version"),
            id=lesson_id,
            status__in=LEARNER_VISIBLE_STATUSES,
            published_version__isnull=False,
        )
        progress, _ = LessonProgress.objects.get_or_create(
            user=request.user,
            lesson=lesson,
            lesson_version=lesson.published_version,
            defaults={"status": LessonProgress.Status.IN_PROGRESS},
        )
        return Response(LessonProgressSerializer(progress).data)


class LessonProgressUpdateView(APIView):
    permission_classes = [IsAuthenticated]

    def patch(self, request, lesson_id):
        lesson = get_object_or_404(
            Lesson.objects.select_related("published_version"),
            id=lesson_id,
            status__in=LEARNER_VISIBLE_STATUSES,
            published_version__isnull=False,
        )
        progress, _ = LessonProgress.objects.get_or_create(
            user=request.user,
            lesson=lesson,
            lesson_version=lesson.published_version,
            defaults={"status": LessonProgress.Status.IN_PROGRESS},
        )
        if "last_position" in request.data and isinstance(request.data["last_position"], dict):
            progress.last_position = request.data["last_position"]
            progress.save(update_fields=["last_position", "updated_at"])

        completed_block_id = request.data.get("completed_block_id")
        if completed_block_id:
            block = LessonBlock.objects.filter(
                id=completed_block_id, lesson_version=lesson.published_version
            ).first()
            if block:
                SectionProgress.objects.get_or_create(
                    user=request.user,
                    lesson_version=lesson.published_version,
                    block=block,
                    defaults={"state": "completed"},
                )

        completed_blocks = list(
            SectionProgress.objects.filter(
                user=request.user, lesson_version=lesson.published_version
            ).values_list("block_id", flat=True)
        )
        data = LessonProgressSerializer(progress).data
        data["completed_block_ids"] = [str(b) for b in completed_blocks]
        return Response(data)


class LessonCompleteView(APIView):
    """Marks lesson activity completion (distinct from evidence-based mastery!)."""

    permission_classes = [IsAuthenticated]

    def post(self, request, lesson_id):
        lesson = get_object_or_404(
            Lesson.objects.select_related("published_version"),
            id=lesson_id,
            status__in=LEARNER_VISIBLE_STATUSES,
            published_version__isnull=False,
        )
        progress, _ = LessonProgress.objects.get_or_create(
            user=request.user,
            lesson=lesson,
            lesson_version=lesson.published_version,
            defaults={"status": LessonProgress.Status.IN_PROGRESS},
        )
        progress.status = LessonProgress.Status.COMPLETED
        if not progress.completed_at:
            progress.completed_at = timezone.now()
        progress.save(update_fields=["status", "completed_at", "updated_at"])

        # Enqueue topic objectives for spaced review when review app is ready
        try:
            from apps.review.services import ensure_review_items_for_lesson

            ensure_review_items_for_lesson(request.user, lesson.published_version)
        except Exception:
            pass

        data = LessonProgressSerializer(progress).data
        data["note"] = "Lesson marked completed. Mastery is calculated separately from practice & review evidence."
        return Response(data)


class LessonResumeView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, lesson_id):
        lesson = get_object_or_404(
            Lesson.objects.select_related("published_version"),
            id=lesson_id,
            status__in=LEARNER_VISIBLE_STATUSES,
            published_version__isnull=False,
        )
        progress = LessonProgress.objects.filter(
            user=request.user, lesson=lesson, lesson_version=lesson.published_version
        ).first()
        completed_blocks = list(
            SectionProgress.objects.filter(
                user=request.user, lesson_version=lesson.published_version
            ).values_list("block_id", flat=True)
        )
        return Response(
            {
                "lesson_id": str(lesson.id),
                "version_id": str(lesson.published_version.id),
                "progress": LessonProgressSerializer(progress).data if progress else None,
                "completed_block_ids": [str(b) for b in completed_blocks],
            }
        )


class ExerciseAttemptCreateView(APIView):
    """Starts a new immutable-once-submitted attempt (retakes increment attempt_number)."""

    permission_classes = [IsAuthenticated]

    @transaction.atomic
    def post(self, request, exercise_id):
        exercise = get_object_or_404(
            Exercise.objects.prefetch_related("questions"),
            id=exercise_id,
            status__in=LEARNER_VISIBLE_STATUSES,
        )
        last_num = (
            ExerciseAttempt.objects.filter(user=request.user, exercise=exercise)
            .aggregate(m=Max("attempt_number"))
            .get("m")
            or 0
        )
        max_score = sum(float(q.points) for q in exercise.questions.all())
        attempt = ExerciseAttempt.objects.create(
            user=request.user,
            exercise=exercise,
            lesson_version=exercise.lesson_version,
            attempt_number=last_num + 1,
            status=ExerciseAttempt.Status.IN_PROGRESS,
            max_score=max_score,
            rubric=exercise.rubric,
        )
        return Response(ExerciseAttemptSerializer(attempt).data, status=status.HTTP_201_CREATED)


class AttemptUpdateView(APIView):
    """Saves in-progress draft answers before submission."""

    permission_classes = [IsAuthenticated]

    def patch(self, request, attempt_id):
        attempt = get_object_or_404(ExerciseAttempt, id=attempt_id, user=request.user)
        if attempt.status != ExerciseAttempt.Status.IN_PROGRESS:
            return error_response(
                code="ATTEMPT_IMMUTABLE",
                message="Submitted attempts are immutable and cannot be modified. Start a new retake attempt.",
                status_code=status.HTTP_409_CONFLICT,
                request=request,
            )
        answers = request.data.get("answers", [])
        if not isinstance(answers, list):
            return error_response(
                code="VALIDATION_ERROR",
                message="answers must be a list of {question_id, response} objects.",
                fields={"answers": ["Must be a list."]},
                request=request,
            )
        questions_by_id = {str(q.id): q for q in attempt.exercise.questions.all()}
        for item in answers:
            qid = str(item.get("question_id", ""))
            if qid in questions_by_id:
                AnswerResponse.objects.update_or_create(
                    attempt=attempt,
                    question=questions_by_id[qid],
                    defaults={"response": item.get("response", {})},
                )
        return Response(ExerciseAttemptSerializer(attempt).data)


class AttemptSubmitView(APIView):
    """Idempotently submits and deterministically grades an attempt on the server."""

    permission_classes = [IsAuthenticated]

    @transaction.atomic
    def post(self, request, attempt_id):
        attempt = get_object_or_404(
            ExerciseAttempt.objects.select_for_update(of=("self",)).select_related("exercise", "rubric"),
            id=attempt_id,
            user=request.user,
        )
        # Idempotent: if already submitted/scored, return the immutable result safely
        if attempt.status != ExerciseAttempt.Status.IN_PROGRESS:
            return Response(self._build_result_payload(attempt), status=status.HTTP_200_OK)

        incoming_answers = request.data.get("answers")
        questions = list(attempt.exercise.questions.all().order_by("sequence"))
        questions_by_id = {str(q.id): q for q in questions}

        if isinstance(incoming_answers, list):
            for item in incoming_answers:
                qid = str(item.get("question_id", ""))
                if qid in questions_by_id:
                    AnswerResponse.objects.update_or_create(
                        attempt=attempt,
                        question=questions_by_id[qid],
                        defaults={"response": item.get("response", {})},
                    )

        existing_responses = {str(r.question_id): r for r in attempt.responses.all()}
        total_score = 0.0
        max_score = 0.0
        any_objective = False
        any_productive = False
        per_question_feedback = []

        for q in questions:
            max_score += float(q.points)
            resp_obj = existing_responses.get(str(q.id))
            resp_payload = resp_obj.response if resp_obj else {}
            result = grade_question(q, resp_payload, attempt.exercise.scoring_config)

            if q.question_type in OBJECTIVE_EXERCISE_TYPES:
                any_objective = True
                total_score += float(result.awarded_points or 0.0)
            else:
                any_productive = True

            if resp_obj:
                resp_obj.awarded_points = result.awarded_points
                resp_obj.is_correct = result.is_correct
                resp_obj.feedback = result.feedback
                resp_obj.save(update_fields=["awarded_points", "is_correct", "feedback", "updated_at"])
            else:
                AnswerResponse.objects.create(
                    attempt=attempt,
                    question=q,
                    response=resp_payload,
                    awarded_points=result.awarded_points,
                    is_correct=result.is_correct,
                    feedback=result.feedback,
                )

            per_question_feedback.append(
                {
                    "question_id": str(q.id),
                    "is_correct": result.is_correct,
                    "awarded_points": result.awarded_points,
                    "max_points": result.max_points,
                    **result.feedback,
                }
            )

        attempt.submitted_at = timezone.now()
        attempt.max_score = round(max_score, 2)
        attempt.grader_version = GRADER_VERSION
        if any_objective and not any_productive:
            attempt.score = round(total_score, 2)
            attempt.status = ExerciseAttempt.Status.SCORED
        else:
            attempt.score = round(total_score, 2) if any_objective else None
            attempt.status = ExerciseAttempt.Status.SUBMITTED
        attempt.feedback = {
            "summary": f"Scored {attempt.score}/{attempt.max_score}" if attempt.score is not None else "Submitted for rubric review.",
            "items": per_question_feedback,
        }
        attempt.save()

        # Record mastery & skill evidence + review scheduling hooks when Phase 5/8 apps exist
        try:
            from apps.assessment.services import record_attempt_evidence

            record_attempt_evidence(attempt)
        except Exception:
            pass

        return Response(self._build_result_payload(attempt), status=status.HTTP_200_OK)

    def _build_result_payload(self, attempt: ExerciseAttempt):
        return {
            "attempt_id": str(attempt.id),
            "attempt_number": attempt.attempt_number,
            "status": attempt.status,
            "score": attempt.score,
            "max_score": attempt.max_score,
            "grader_version": attempt.grader_version,
            "submitted_at": attempt.submitted_at.isoformat() if attempt.submitted_at else None,
            "feedback": attempt.feedback.get("items", []),
            "next_action": {
                "type": "review" if (attempt.score is not None and attempt.max_score > 0 and attempt.score < attempt.max_score) else "continue",
                "target_id": str(attempt.exercise_id),
            },
        }


class AttemptResultView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, attempt_id):
        attempt = get_object_or_404(
            ExerciseAttempt.objects.prefetch_related("responses__question"),
            id=attempt_id,
            user=request.user,
        )
        if attempt.status == ExerciseAttempt.Status.IN_PROGRESS:
            return error_response(
                code="NOT_SUBMITTED",
                message="Results and explanations are available only after submitting the attempt.",
                status_code=status.HTTP_400_BAD_REQUEST,
                request=request,
            )
        return Response(ExerciseAttemptSerializer(attempt).data)


class AttemptHistoryView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, attempt_id):
        # Accept either an attempt_id (return history for its exercise) or exercise_id
        attempt = ExerciseAttempt.objects.filter(id=attempt_id, user=request.user).first()
        exercise_id = attempt.exercise_id if attempt else attempt_id
        history = ExerciseAttempt.objects.filter(
            user=request.user, exercise_id=exercise_id
        ).prefetch_related("responses__question").order_by("-attempt_number")
        return Response({"results": ExerciseAttemptSerializer(history, many=True).data})


class LearnerNoteListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        qs = LearnerNote.objects.filter(user=request.user)
        target_id = request.query_params.get("target_id")
        if target_id:
            qs = qs.filter(target_id=target_id)
        return Response(
            {
                "results": [
                    {
                        "id": str(n.id),
                        "target_type": n.target_type,
                        "target_id": str(n.target_id),
                        "body": n.body,
                        "updated_at": n.updated_at.isoformat(),
                    }
                    for n in qs
                ]
            }
        )

    def post(self, request):
        target_type = request.data.get("target_type", "lesson")
        target_id = request.data.get("target_id")
        body = str(request.data.get("body", "")).strip()
        if not target_id or not body:
            return error_response(
                code="VALIDATION_ERROR",
                message="target_id and body are required.",
                request=request,
            )
        note = LearnerNote.objects.create(
            user=request.user, target_type=target_type, target_id=target_id, body=body
        )
        return Response(
            {
                "id": str(note.id),
                "target_type": note.target_type,
                "target_id": str(note.target_id),
                "body": note.body,
                "updated_at": note.updated_at.isoformat(),
            },
            status=status.HTTP_201_CREATED,
        )


class BookmarkListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        qs = Bookmark.objects.filter(user=request.user)
        return Response(
            {
                "results": [
                    {
                        "id": str(b.id),
                        "target_type": b.target_type,
                        "target_id": str(b.target_id),
                        "created_at": b.created_at.isoformat(),
                    }
                    for b in qs
                ]
            }
        )

    def post(self, request):
        target_type = request.data.get("target_type", "lesson")
        target_id = request.data.get("target_id")
        if not target_id:
            return error_response(code="VALIDATION_ERROR", message="target_id is required.", request=request)
        bm, created = Bookmark.objects.get_or_create(
            user=request.user, target_type=target_type, target_id=target_id
        )
        return Response(
            {"id": str(bm.id), "target_type": bm.target_type, "target_id": str(bm.target_id), "bookmarked": True},
            status=status.HTTP_201_CREATED if created else status.HTTP_200_OK,
        )
