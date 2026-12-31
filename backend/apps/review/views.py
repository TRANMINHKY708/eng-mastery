from django.shortcuts import get_object_or_404
from django.utils import timezone
from rest_framework import serializers, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.common.exceptions import error_response
from apps.review.models import ReviewEvent, ReviewItem
from apps.review.services import record_review_response


class ReviewItemSerializer(serializers.ModelSerializer):
    is_overdue = serializers.SerializerMethodField()

    class Meta:
        model = ReviewItem
        fields = [
            "id",
            "item_type",
            "item_id",
            "label",
            "prompt_data",
            "due_at",
            "is_overdue",
            "interval_days",
            "ease_factor",
            "lapse_count",
            "review_count",
            "scheduler_version",
            "status",
        ]

    def get_is_overdue(self, obj: ReviewItem) -> bool:
        return obj.due_at <= timezone.now()


class ReviewEventSerializer(serializers.ModelSerializer):
    item_label = serializers.CharField(source="review_item.label", read_only=True)

    class Meta:
        model = ReviewEvent
        fields = [
            "id",
            "review_item",
            "item_label",
            "response",
            "duration_seconds",
            "reviewed_at",
            "outcome",
            "interval_before",
            "interval_after",
        ]


class ReviewQueueView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        now = timezone.now()
        items = ReviewItem.objects.filter(
            user=request.user,
            status__in=[ReviewItem.Status.ACTIVE, ReviewItem.Status.RELEARNING],
        ).order_by("due_at")
        due_items = [i for i in items if i.due_at <= now]
        upcoming_items = [i for i in items if i.due_at > now][:20]
        return Response(
            {
                "due_count": len(due_items),
                "overdue_count": sum(1 for i in due_items if i.interval_days > 0),
                "new_count": sum(1 for i in due_items if i.review_count == 0),
                "due": ReviewItemSerializer(due_items, many=True).data,
                "upcoming": ReviewItemSerializer(upcoming_items, many=True).data,
            }
        )


class ReviewItemAnswerView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, item_id):
        item = get_object_or_404(ReviewItem, id=item_id, user=request.user)
        response_val = str(request.data.get("response", "")).strip().lower()
        if response_val not in {"again", "hard", "good", "easy"}:
            return error_response(
                code="VALIDATION_ERROR",
                message="response must be one of: again, hard, good, easy.",
                fields={"response": ["Must be again, hard, good, or easy."]},
                request=request,
            )
        duration = request.data.get("duration_seconds", 0)
        event = record_review_response(item, response_val, duration_seconds=duration)
        item.refresh_from_db()
        return Response(
            {
                "item": ReviewItemSerializer(item).data,
                "event": ReviewEventSerializer(event).data,
            },
            status=status.HTTP_200_OK,
        )


class ReviewHistoryView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        events = ReviewEvent.objects.filter(review_item__user=request.user).select_related("review_item")[:50]
        return Response({"results": ReviewEventSerializer(events, many=True).data})
