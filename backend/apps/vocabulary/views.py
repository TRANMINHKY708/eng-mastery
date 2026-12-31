from django.db import transaction
from django.db.models import Count, Q
from django.shortcuts import get_object_or_404
from django.utils import timezone
from rest_framework import status, viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.common.exceptions import error_response
from apps.common.permissions import IsContentEditorOrAdmin
from apps.curriculum.models import LEARNER_VISIBLE_STATUSES
from apps.review.models import ReviewItem
from apps.review.scheduler import compute_next_schedule
from apps.vocabulary.models import (
    Collocation,
    LearnerLexicalState,
    LexicalEntry,
    LexicalReviewEvent,
    LexicalSense,
)
from apps.vocabulary.serializers import (
    CollocationSerializer,
    LexicalEntryDetailSerializer,
    LexicalEntryListSerializer,
    LexicalSenseSerializer,
)


class LearnerVocabularyViewSet(viewsets.ReadOnlyModelViewSet):
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        base = LexicalEntry.objects.filter(status__in=LEARNER_VISIBLE_STATUSES)
        if self.action == "retrieve":
            qs = base.prefetch_related(
                "pronunciations",
                "senses__level",
                "senses__topic",
                "senses__examples",
                "senses__collocations__level",
                "senses__outgoing_relations__target_sense__entry",
            )
        else:
            qs = base.prefetch_related("pronunciations", "senses__level")
        q = self.request.query_params.get("q")
        level = self.request.query_params.get("level")
        topic = self.request.query_params.get("topic")
        pos = self.request.query_params.get("pos")
        if q:
            qs = qs.filter(
                Q(normalized_lemma__icontains=q.strip().lower())
                | Q(senses__gloss_vi__icontains=q)
                | Q(senses__definition_en__icontains=q)
            )
        if level:
            qs = qs.filter(senses__level__code__iexact=level)
        if topic:
            qs = qs.filter(Q(senses__topic__code__iexact=topic) | Q(senses__topic__id=topic))
        if pos:
            qs = qs.filter(senses__part_of_speech__iexact=pos)
        return qs.distinct()

    def get_serializer_class(self):
        return LexicalEntryDetailSerializer if self.action == "retrieve" else LexicalEntryListSerializer


class VocabularyReviewQueueView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        now = timezone.now()
        level_filter = request.query_params.get("level", "").strip()
        topic_filter = request.query_params.get("topic", "").strip()

        due_qs = (
            LearnerLexicalState.objects.filter(
                user=request.user,
                state__in=[LearnerLexicalState.State.LEARNING, LearnerLexicalState.State.REVIEW],
                next_review_at__lte=now,
            )
            .select_related("sense", "sense__entry", "sense__level", "sense__topic")
            .prefetch_related("sense__examples", "sense__collocations", "sense__entry__pronunciations")
            .order_by("next_review_at")
        )
        if level_filter:
            due_qs = due_qs.filter(sense__level__code__iexact=level_filter)
        if topic_filter:
            due_qs = due_qs.filter(sense__topic__code__iexact=topic_filter)
        due_states = list(due_qs[:25])

        studied_ids = set(
            LearnerLexicalState.objects.filter(user=request.user).values_list("sense_id", flat=True)
        )
        new_qs = (
            LexicalSense.objects.filter(entry__status__in=LEARNER_VISIBLE_STATUSES)
            .exclude(id__in=studied_ids)
            .select_related("entry", "level", "topic")
            .prefetch_related("examples", "collocations", "entry__pronunciations")
            .order_by("level__sequence", "entry__normalized_lemma")
        )
        if level_filter:
            new_qs = new_qs.filter(level__code__iexact=level_filter)
        if topic_filter:
            new_qs = new_qs.filter(topic__code__iexact=topic_filter)
        new_senses = list(new_qs[:20])

        cards = []
        for st in due_states:
            cards.append(self._serialize_card(st.sense, state=st.state, due=True, interval_days=st.interval_days))
        for sense in new_senses:
            cards.append(self._serialize_card(sense, state="new", due=False, interval_days=0.0))

        grouped = (
            LexicalSense.objects.filter(
                entry__status__in=LEARNER_VISIBLE_STATUSES, level__isnull=False
            )
            .values("level__code")
            .annotate(total=Count("id"))
        )
        band_counts = {row["level__code"]: row["total"] for row in grouped}

        return Response(
            {
                "due_count": len(due_states),
                "new_count": len(new_senses),
                "curated_inventory_count": LexicalEntry.objects.filter(status__in=LEARNER_VISIBLE_STATUSES).count(),
                "total_senses_count": LexicalSense.objects.filter(entry__status__in=LEARNER_VISIBLE_STATUSES).count(),
                "band_counts": band_counts,
                "cards": cards,
            }
        )

    def _serialize_card(self, sense: LexicalSense, *, state: str, due: bool, interval_days: float):
        first_ex = sense.examples.first()
        first_col = sense.collocations.first()
        pron = sense.entry.pronunciations.first()
        return {
            "sense_id": str(sense.id),
            "entry_id": str(sense.entry_id),
            "lemma": sense.entry.lemma,
            "part_of_speech": sense.part_of_speech,
            "ipa": pron.ipa if pron else "",
            "level": sense.level.code if sense.level else None,
            "gloss_vi": sense.gloss_vi,
            "definition_en": sense.definition_en,
            "example": first_ex.sentence if first_ex else "",
            "example_vi": first_ex.translation_vi if first_ex else "",
            "collocation": first_col.phrase if first_col else "",
            "state": state,
            "is_due": due,
            "interval_days": interval_days,
        }


class VocabularyReviewAnswerView(APIView):
    permission_classes = [IsAuthenticated]

    @transaction.atomic
    def post(self, request, sense_id):
        sense = get_object_or_404(LexicalSense.objects.select_related("entry"), id=sense_id)
        mode = str(request.data.get("mode", "recall")).strip().lower()
        response_val = str(request.data.get("response", "good")).strip().lower()
        if mode not in {c[0] for c in LexicalReviewEvent.Mode.choices}:
            return error_response(
                code="VALIDATION_ERROR",
                message="Invalid flashcard mode.",
                fields={"mode": ["Must be recognition, recall, spelling, cloze, or collocation."]},
                request=request,
            )
        if response_val not in {"again", "hard", "good", "easy"}:
            return error_response(
                code="VALIDATION_ERROR",
                message="Invalid review response.",
                fields={"response": ["Must be again, hard, good, or easy."]},
                request=request,
            )

        now = timezone.now()
        state, _ = LearnerLexicalState.objects.get_or_create(
            user=request.user,
            sense=sense,
            defaults={"state": LearnerLexicalState.State.LEARNING},
        )
        interval_before = state.interval_days
        sched = compute_next_schedule(
            current_interval=state.interval_days,
            current_ease=state.ease_factor,
            current_lapses=state.lapse_count,
            response=response_val,
            now=now,
        )
        is_correct = response_val != "again"
        score_delta = {"again": 20.0, "hard": 65.0, "good": 85.0, "easy": 100.0}[response_val]

        # Blend mode-specific evidence separately
        def blend(prev: float, new: float) -> float:
            return round(new if prev == 0 else (0.6 * prev + 0.4 * new), 1)

        if mode == "recognition":
            state.recognition_score = blend(state.recognition_score, score_delta)
        elif mode == "recall":
            state.recall_score = blend(state.recall_score, score_delta)
        elif mode == "spelling":
            state.spelling_score = blend(state.spelling_score, score_delta)
        else:
            state.context_score = blend(state.context_score, score_delta)

        state.interval_days = sched.interval_days
        state.ease_factor = sched.ease_factor
        state.lapse_count = sched.lapse_count
        state.next_review_at = sched.due_at
        state.scheduler_version = sched.scheduler_version
        if sched.interval_days >= 21 and is_correct:
            state.state = LearnerLexicalState.State.KNOWN
        elif is_correct:
            state.state = LearnerLexicalState.State.REVIEW
        else:
            state.state = LearnerLexicalState.State.LEARNING
        state.save()

        LexicalReviewEvent.objects.create(
            lexical_state=state,
            mode=mode,
            response=response_val,
            is_correct=is_correct,
            interval_before=interval_before,
            interval_after=sched.interval_days,
            reviewed_at=now,
        )

        # Mirror into unified ReviewItem queue
        ReviewItem.objects.update_or_create(
            user=request.user,
            item_type=ReviewItem.ItemType.VOCABULARY,
            item_id=sense.id,
            defaults={
                "label": f"{sense.entry.lemma} ({sense.part_of_speech}) — {sense.gloss_vi}",
                "prompt_data": {
                    "lemma": sense.entry.lemma,
                    "gloss_vi": sense.gloss_vi,
                    "definition_en": sense.definition_en,
                },
                "due_at": sched.due_at,
                "interval_days": sched.interval_days,
                "ease_factor": sched.ease_factor,
                "lapse_count": sched.lapse_count,
                "status": sched.status,
                "scheduler_version": sched.scheduler_version,
            },
        )

        return Response(
            {
                "sense_id": str(sense.id),
                "state": state.state,
                "mode": mode,
                "recognition_score": state.recognition_score,
                "recall_score": state.recall_score,
                "spelling_score": state.spelling_score,
                "context_score": state.context_score,
                "interval_days": state.interval_days,
                "ease_factor": state.ease_factor,
                "next_review_at": state.next_review_at.isoformat(),
            },
            status=status.HTTP_200_OK,
        )


class AdminLexicalEntryViewSet(viewsets.ModelViewSet):
    permission_classes = [IsContentEditorOrAdmin]
    queryset = LexicalEntry.objects.prefetch_related("senses", "pronunciations").all()
    serializer_class = LexicalEntryDetailSerializer


class AdminLexicalSenseViewSet(viewsets.ModelViewSet):
    permission_classes = [IsContentEditorOrAdmin]
    queryset = LexicalSense.objects.select_related("entry", "level", "topic").all()
    serializer_class = LexicalSenseSerializer


class AdminCollocationViewSet(viewsets.ModelViewSet):
    permission_classes = [IsContentEditorOrAdmin]
    queryset = Collocation.objects.select_related("sense", "level").all()
    serializer_class = CollocationSerializer
