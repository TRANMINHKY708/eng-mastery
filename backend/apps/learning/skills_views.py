from django.conf import settings
from django.db import transaction
from django.db.models import Max
from django.shortcuts import get_object_or_404
from django.utils import timezone
from rest_framework import serializers, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.accounts.models import ConsentRecord
from apps.assessment.models import SkillEvidence
from apps.common.audit import log_audit_event
from apps.common.exceptions import error_response
from apps.curriculum.models import LEARNER_VISIBLE_STATUSES
from apps.exercises.models import Exercise, ExerciseType
from apps.exercises.serializers import LearnerExerciseDetailSerializer
from apps.learning.models import ExerciseAttempt, SpeakingSubmission, WritingRevision, WritingSubmission
from apps.media.models import MediaAsset
from apps.media.storage import default_storage_adapter

ALLOWED_AUDIO_MIMES = {
    "audio/webm",
    "audio/ogg",
    "audio/wav",
    "audio/x-wav",
    "audio/mpeg",
    "audio/mp3",
    "audio/mp4",
}


def _strip_listening_transcript(serialized_data: dict) -> dict:
    payload = dict(serialized_data.get("payload") or {})
    if "transcript" in payload:
        payload["transcript_hidden"] = True
        payload.pop("transcript", None)
    serialized_data["payload"] = payload
    return serialized_data


class SkillTaskListView(APIView):
    permission_classes = [IsAuthenticated]
    exercise_type: str = ""
    hide_transcript: bool = False

    def get(self, request):
        qs = (
            Exercise.objects.filter(
                exercise_type=self.exercise_type, status__in=LEARNER_VISIBLE_STATUSES
            )
            .select_related("rubric", "topic")
            .prefetch_related("questions", "rubric__criteria")
        )
        items = []
        for ex in qs:
            data = LearnerExerciseDetailSerializer(ex).data
            if self.hide_transcript:
                data = _strip_listening_transcript(data)
            items.append(data)
        return Response({"results": items})


class SkillTaskDetailView(APIView):
    permission_classes = [IsAuthenticated]
    exercise_type: str = ""
    hide_transcript: bool = False

    def get(self, request, task_id):
        ex = get_object_or_404(
            Exercise.objects.select_related("rubric", "topic").prefetch_related("questions", "rubric__criteria"),
            id=task_id,
            exercise_type=self.exercise_type,
            status__in=LEARNER_VISIBLE_STATUSES,
        )
        data = LearnerExerciseDetailSerializer(ex).data
        if self.hide_transcript:
            data = _strip_listening_transcript(data)
        return Response(data)


class ListeningTaskListView(SkillTaskListView):
    exercise_type = ExerciseType.LISTENING_COMPREHENSION
    hide_transcript = True


class ListeningTaskDetailView(SkillTaskDetailView):
    exercise_type = ExerciseType.LISTENING_COMPREHENSION
    hide_transcript = True


class ListeningAudioScriptView(APIView):
    """Provides the speech synthesis script/metadata for audio playback without exposing visual transcript."""

    permission_classes = [IsAuthenticated]

    def get(self, request, task_id):
        ex = get_object_or_404(
            Exercise,
            id=task_id,
            exercise_type=ExerciseType.LISTENING_COMPREHENSION,
            status__in=LEARNER_VISIBLE_STATUSES,
        )
        payload = ex.payload or {}
        return Response(
            {
                "task_id": str(ex.id),
                "audio_script": payload.get("transcript", ""),
                "speaker": payload.get("speaker", ""),
                "accent": payload.get("accent", "International English"),
                "duration_seconds": payload.get("duration_seconds", 30),
            }
        )


class ListeningTranscriptView(APIView):
    """Gated transcript reveal: unlocks after learner submits an attempt (or explicit reveal flag after attempt)."""

    permission_classes = [IsAuthenticated]

    def get(self, request, task_id):
        ex = get_object_or_404(
            Exercise,
            id=task_id,
            exercise_type=ExerciseType.LISTENING_COMPREHENSION,
            status__in=LEARNER_VISIBLE_STATUSES,
        )
        has_submitted = ExerciseAttempt.objects.filter(
            user=request.user,
            exercise=ex,
            status__in=[ExerciseAttempt.Status.SUBMITTED, ExerciseAttempt.Status.SCORED, ExerciseAttempt.Status.REVIEWED],
        ).exists()
        if not has_submitted:
            return error_response(
                code="TRANSCRIPT_LOCKED",
                message="Submit your first listening attempt before revealing the transcript.",
                status_code=status.HTTP_403_FORBIDDEN,
                request=request,
            )
        return Response(
            {
                "task_id": str(ex.id),
                "transcript": (ex.payload or {}).get("transcript", ""),
                "speaker": (ex.payload or {}).get("speaker", ""),
                "accent": (ex.payload or {}).get("accent", ""),
            }
        )


class ReadingTaskListView(SkillTaskListView):
    exercise_type = ExerciseType.READING_COMPREHENSION


class ReadingTaskDetailView(SkillTaskDetailView):
    exercise_type = ExerciseType.READING_COMPREHENSION


class WritingTaskListView(SkillTaskListView):
    exercise_type = ExerciseType.WRITING_RESPONSE


class WritingTaskDetailView(SkillTaskDetailView):
    exercise_type = ExerciseType.WRITING_RESPONSE


class SpeakingTaskListView(SkillTaskListView):
    exercise_type = ExerciseType.SPEAKING_RESPONSE


class SpeakingTaskDetailView(SkillTaskDetailView):
    exercise_type = ExerciseType.SPEAKING_RESPONSE


class PronunciationTaskListView(SkillTaskListView):
    exercise_type = ExerciseType.PRONUNCIATION_RECORDING


class PronunciationTaskDetailView(SkillTaskDetailView):
    exercise_type = ExerciseType.PRONUNCIATION_RECORDING


class CommunicationScenarioListView(SkillTaskListView):
    exercise_type = ExerciseType.ROLE_PLAY


class CommunicationScenarioDetailView(SkillTaskDetailView):
    exercise_type = ExerciseType.ROLE_PLAY


# ---------- Writing Workflow (Draft -> Autosave -> Immutable Snapshot -> Revisions) ----------

class WritingRevisionSerializer(serializers.ModelSerializer):
    class Meta:
        model = WritingRevision
        fields = ["id", "revision_number", "text", "word_count", "rubric_scores", "feedback", "created_at"]


class WritingSubmissionSerializer(serializers.ModelSerializer):
    revisions = WritingRevisionSerializer(many=True, read_only=True)
    exercise_title = serializers.CharField(source="exercise.title", read_only=True)

    class Meta:
        model = WritingSubmission
        fields = [
            "id",
            "exercise",
            "exercise_title",
            "original_text",
            "word_count",
            "submitted_at",
            "rubric",
            "review_status",
            "rubric_scores",
            "feedback",
            "revisions",
            "created_at",
            "updated_at",
        ]


class WritingDraftListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        subs = WritingSubmission.objects.filter(user=request.user).select_related("exercise").prefetch_related("revisions")
        return Response({"results": WritingSubmissionSerializer(subs, many=True).data})

    def post(self, request):
        exercise = get_object_or_404(
            Exercise,
            id=request.data.get("exercise"),
            exercise_type=ExerciseType.WRITING_RESPONSE,
            status__in=LEARNER_VISIBLE_STATUSES,
        )
        sub = WritingSubmission.objects.create(
            user=request.user,
            exercise=exercise,
            original_text=str(request.data.get("text", "")),
            rubric=exercise.rubric,
            review_status=WritingSubmission.ReviewStatus.DRAFT,
        )
        return Response(WritingSubmissionSerializer(sub).data, status=status.HTTP_201_CREATED)


class WritingDraftDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, draft_id):
        sub = get_object_or_404(WritingSubmission.objects.prefetch_related("revisions"), id=draft_id, user=request.user)
        return Response(WritingSubmissionSerializer(sub).data)

    def patch(self, request, draft_id):
        sub = get_object_or_404(WritingSubmission, id=draft_id, user=request.user)
        if sub.review_status != WritingSubmission.ReviewStatus.DRAFT:
            return error_response(
                code="SNAPSHOT_IMMUTABLE",
                message="Submitted writing snapshot is immutable. Create a new revision instead.",
                status_code=status.HTTP_409_CONFLICT,
                request=request,
            )
        if "text" in request.data:
            sub.original_text = str(request.data["text"])
            sub.save()
        return Response(WritingSubmissionSerializer(sub).data)


class WritingDraftSubmitView(APIView):
    permission_classes = [IsAuthenticated]

    @transaction.atomic
    def post(self, request, draft_id):
        sub = get_object_or_404(WritingSubmission.objects.select_related("exercise", "rubric"), id=draft_id, user=request.user)
        if sub.review_status != WritingSubmission.ReviewStatus.DRAFT:
            return Response(WritingSubmissionSerializer(sub).data)

        if "text" in request.data:
            sub.original_text = str(request.data["text"])
        if not sub.original_text.strip():
            return error_response(
                code="EMPTY_SUBMISSION",
                message="Cannot submit an empty writing draft.",
                fields={"text": ["Write your response before submitting."]},
                request=request,
            )

        rubric_scores = request.data.get("rubric_scores") or {}
        sub.submitted_at = timezone.now()
        sub.review_status = (
            WritingSubmission.ReviewStatus.SELF_REVIEWED
            if rubric_scores
            else WritingSubmission.ReviewStatus.SUBMITTED
        )
        sub.rubric_scores = rubric_scores
        sub.feedback = {
            "rubric_code": sub.rubric.code if sub.rubric else None,
            "rubric_version": sub.rubric.version if sub.rubric else None,
            "word_count": len(sub.original_text.split()),
            "note": "Original submission preserved as immutable snapshot. Use Revisions to iterate on your draft.",
        }
        sub.save()

        # Record Writing skill evidence if self-rubric scores provided
        if rubric_scores and isinstance(rubric_scores, dict):
            vals = [float(v) for v in rubric_scores.values() if isinstance(v, (int, float))]
            if vals:
                pct = round(min(100.0, (sum(vals) / (len(vals) * 5.0)) * 100.0), 1)
                SkillEvidence.objects.create(
                    user=request.user,
                    skill="WRI",
                    cognitive_dimension="A",
                    source_type="writing",
                    source_id=sub.id,
                    session_key=f"writing:{sub.id}",
                    score=pct,
                    rubric_version=f"{sub.rubric.code}:v{sub.rubric.version}" if sub.rubric else "self",
                )
        return Response(WritingSubmissionSerializer(sub).data)


class WritingRevisionCreateView(APIView):
    permission_classes = [IsAuthenticated]

    @transaction.atomic
    def post(self, request, submission_id):
        sub = get_object_or_404(WritingSubmission, id=submission_id, user=request.user)
        if sub.review_status == WritingSubmission.ReviewStatus.DRAFT:
            return error_response(
                code="NOT_SUBMITTED",
                message="Submit your initial draft before creating a revision.",
                request=request,
            )
        text = str(request.data.get("text", "")).strip()
        if not text:
            return error_response(
                code="VALIDATION_ERROR",
                message="Revision text cannot be empty.",
                fields={"text": ["Provide revised text."]},
                request=request,
            )
        last_rev = sub.revisions.aggregate(m=Max("revision_number")).get("m") or 0
        rev = WritingRevision.objects.create(
            submission=sub,
            revision_number=last_rev + 1,
            text=text,
            rubric_scores=request.data.get("rubric_scores") or {},
            feedback={"note": "Revision saved while preserving original snapshot."},
        )
        return Response(WritingRevisionSerializer(rev).data, status=status.HTTP_201_CREATED)


class WritingFeedbackView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, submission_id):
        sub = get_object_or_404(
            WritingSubmission.objects.select_related("rubric").prefetch_related("revisions", "rubric__criteria"),
            id=submission_id,
            user=request.user,
        )
        criteria = [
            {"code": c.code, "name": c.name, "description": c.description, "max_score": c.max_score}
            for c in (sub.rubric.criteria.all() if sub.rubric else [])
        ]
        return Response(
            {
                "submission_id": str(sub.id),
                "review_status": sub.review_status,
                "rubric_version": f"{sub.rubric.code}:v{sub.rubric.version}" if sub.rubric else None,
                "criteria": criteria,
                "rubric_scores": sub.rubric_scores,
                "feedback": sub.feedback,
                "revisions_count": sub.revisions.count(),
            }
        )


# ---------- Speaking & Pronunciation Workflow (Consent-Gated Audio + Safe Deletion) ----------

class SpeakingRecordingUploadView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        active_consent = ConsentRecord.objects.filter(
            user=request.user,
            consent_type=ConsentRecord.ConsentType.AUDIO_RECORDING,
            revoked_at__isnull=True,
        ).first()
        if not active_consent:
            return error_response(
                code="CONSENT_REQUIRED",
                message="Explicit audio recording storage consent is required before uploading persistent recordings.",
                status_code=status.HTTP_403_FORBIDDEN,
                request=request,
            )

        uploaded = request.FILES.get("file")
        if not uploaded:
            return error_response(
                code="MISSING_FILE",
                message="An audio file is required.",
                fields={"file": ["Provide a recorded audio file."]},
                request=request,
            )
        if uploaded.size > settings.MAX_UPLOAD_SIZE:
            return error_response(
                code="FILE_TOO_LARGE",
                message="Audio recording exceeds maximum upload limit.",
                request=request,
            )
        mime_type = (getattr(uploaded, "content_type", "") or "").split(";")[0].strip().lower()
        if mime_type not in ALLOWED_AUDIO_MIMES:
            return error_response(
                code="UNSUPPORTED_MEDIA_TYPE",
                message=f"Unsupported audio MIME type: {mime_type}",
                request=request,
            )

        ext = uploaded.name.rsplit(".", 1)[-1] if "." in uploaded.name else "webm"
        raw = uploaded.read()
        key, checksum = default_storage_adapter.save_bytes(raw, subdir="learner_recordings", extension=ext)
        asset = MediaAsset.objects.create(
            resource=None,
            owner=request.user,
            storage_key=key,
            mime_type=mime_type,
            size_bytes=len(raw),
            checksum=checksum,
        )
        return Response(
            {
                "recording_id": str(asset.id),
                "consent_id": str(active_consent.id),
                "mime_type": asset.mime_type,
                "size_bytes": asset.size_bytes,
                "playback_url": f"/api/v1/media/{asset.id}/",
            },
            status=status.HTTP_201_CREATED,
        )


class SpeakingRecordingDeleteView(APIView):
    permission_classes = [IsAuthenticated]

    def delete(self, request, recording_id):
        asset = get_object_or_404(
            MediaAsset, id=recording_id, owner=request.user, resource__isnull=True
        )
        asset.delete_file_safely()
        log_audit_event(
            actor=request.user,
            action="speaking.recording_deleted",
            object_type="MediaAsset",
            object_id=str(asset.id),
        )
        return Response({"deleted": True, "recording_id": str(asset.id)})


class SpeakingSubmissionListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        subs = SpeakingSubmission.objects.filter(user=request.user).select_related("exercise", "media_asset")
        return Response(
            {
                "results": [
                    {
                        "id": str(s.id),
                        "exercise": str(s.exercise_id),
                        "exercise_title": s.exercise.title,
                        "recording_id": str(s.media_asset_id) if (s.media_asset and s.media_asset.status == "active") else None,
                        "is_text_fallback": s.is_text_fallback,
                        "text_fallback": s.text_fallback,
                        "transcript": s.transcript,
                        "self_assessment": s.self_assessment,
                        "feedback": s.feedback,
                        "created_at": s.created_at.isoformat(),
                    }
                    for s in subs
                ]
            }
        )

    def post(self, request):
        exercise = get_object_or_404(
            Exercise,
            id=request.data.get("exercise"),
            exercise_type__in=[ExerciseType.SPEAKING_RESPONSE, ExerciseType.PRONUNCIATION_RECORDING],
            status__in=LEARNER_VISIBLE_STATUSES,
        )
        recording_id = request.data.get("recording_id")
        is_text_fallback = bool(request.data.get("is_text_fallback", False))
        text_fallback = str(request.data.get("text_fallback", "")).strip()
        self_assessment = request.data.get("self_assessment") or {}

        asset = None
        consent = None
        if recording_id:
            asset = get_object_or_404(MediaAsset, id=recording_id, owner=request.user, status=MediaAsset.Status.ACTIVE)
            consent = ConsentRecord.objects.filter(
                user=request.user, consent_type=ConsentRecord.ConsentType.AUDIO_RECORDING, revoked_at__isnull=True
            ).first()
            if not consent:
                return error_response(
                    code="CONSENT_REQUIRED",
                    message="Active audio consent required to link a recording.",
                    status_code=status.HTTP_403_FORBIDDEN,
                    request=request,
                )
        elif not is_text_fallback or not text_fallback:
            return error_response(
                code="VALIDATION_ERROR",
                message="Provide either a consented recording_id or an explicit text fallback response.",
                request=request,
            )

        feedback = {
            "pronunciation_scoring_limitation": (
                "No automated acoustic phonetic model is configured; pronunciation is NEVER scored from transcript alone. "
                "Use audio replay and the rubric for self-review or human review."
            ),
            "is_speaking_evidence": not is_text_fallback,
        }
        if is_text_fallback:
            feedback["text_fallback_notice"] = (
                "Text fallback recorded for practice continuity; NOT counted as spoken/pronunciation evidence."
            )

        sub = SpeakingSubmission.objects.create(
            user=request.user,
            exercise=exercise,
            media_asset=asset,
            consent_record=consent,
            transcript=str(request.data.get("transcript", "")),
            text_fallback=text_fallback,
            is_text_fallback=is_text_fallback,
            self_assessment=self_assessment,
            rubric=exercise.rubric,
            feedback=feedback,
        )

        # Record skill evidence ONLY for genuine audio recordings (NOT text fallback!)
        if not is_text_fallback and isinstance(self_assessment, dict) and self_assessment:
            vals = [float(v) for v in self_assessment.values() if isinstance(v, (int, float))]
            if vals:
                pct = round(min(100.0, (sum(vals) / (len(vals) * 5.0)) * 100.0), 1)
                skill_code = "PRO" if exercise.exercise_type == ExerciseType.PRONUNCIATION_RECORDING else "SPE"
                SkillEvidence.objects.create(
                    user=request.user,
                    skill=skill_code,
                    cognitive_dimension="A",
                    source_type="speaking",
                    source_id=sub.id,
                    session_key=f"speaking:{sub.id}",
                    score=pct,
                    rubric_version=f"{exercise.rubric.code}:v{exercise.rubric.version}" if exercise.rubric else "self",
                )

        return Response(
            {
                "id": str(sub.id),
                "recording_id": str(asset.id) if asset else None,
                "is_text_fallback": sub.is_text_fallback,
                "self_assessment": sub.self_assessment,
                "feedback": sub.feedback,
            },
            status=status.HTTP_201_CREATED,
        )


class PronunciationSelfAssessmentView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, recording_id):
        sub = get_object_or_404(SpeakingSubmission, id=recording_id, user=request.user)
        sub.self_assessment = request.data.get("self_assessment") or {}
        sub.review_status = "self_reviewed"
        sub.save(update_fields=["self_assessment", "review_status", "updated_at"])
        return Response(
            {
                "id": str(sub.id),
                "self_assessment": sub.self_assessment,
                "note": "Self-assessment saved. Pronunciation intelligibility is never fabricated from text transcripts.",
            }
        )


class CommunicationScenarioResponseView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, scenario_id):
        ex = get_object_or_404(
            Exercise.objects.select_related("rubric"),
            id=scenario_id,
            exercise_type=ExerciseType.ROLE_PLAY,
            status__in=LEARNER_VISIBLE_STATUSES,
        )
        response_text = str(request.data.get("response_text", "")).strip()
        if not response_text:
            return error_response(
                code="VALIDATION_ERROR",
                message="Provide your pragmatic scenario response.",
                fields={"response_text": ["Response cannot be empty."]},
                request=request,
            )
        self_rating = request.data.get("self_rating") or {}
        last_num = ExerciseAttempt.objects.filter(user=request.user, exercise=ex).aggregate(m=Max("attempt_number")).get("m") or 0
        attempt = ExerciseAttempt.objects.create(
            user=request.user,
            exercise=ex,
            attempt_number=last_num + 1,
            status=ExerciseAttempt.Status.SUBMITTED,
            submitted_at=timezone.now(),
            rubric=ex.rubric,
            feedback={
                "response_text": response_text,
                "self_rating": self_rating,
                "alternative_expressions": (ex.payload or {}).get("alternative_expressions", []),
                "register": (ex.payload or {}).get("register", ""),
            },
        )
        if isinstance(self_rating, dict) and self_rating:
            vals = [float(v) for v in self_rating.values() if isinstance(v, (int, float))]
            if vals:
                pct = round(min(100.0, (sum(vals) / (len(vals) * 5.0)) * 100.0), 1)
                SkillEvidence.objects.create(
                    user=request.user,
                    skill="COM",
                    cognitive_dimension="A",
                    source_type="communication",
                    source_id=attempt.id,
                    session_key=f"com:{attempt.id}",
                    score=pct,
                    rubric_version=f"{ex.rubric.code}:v{ex.rubric.version}" if ex.rubric else "self",
                )
        return Response(
            {
                "attempt_id": str(attempt.id),
                "register": (ex.payload or {}).get("register", ""),
                "alternative_expressions": (ex.payload or {}).get("alternative_expressions", []),
                "note": "Compare your response's tone, directness, and politeness against the register alternatives.",
            },
            status=status.HTTP_201_CREATED,
        )
