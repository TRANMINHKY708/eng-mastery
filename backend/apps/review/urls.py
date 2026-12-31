from django.urls import path

from apps.review.views import ReviewHistoryView, ReviewItemAnswerView, ReviewQueueView

urlpatterns = [
    path("review/queue/", ReviewQueueView.as_view(), name="review-queue"),
    path("review/items/<uuid:item_id>/answer/", ReviewItemAnswerView.as_view(), name="review-item-answer"),
    path("review/history/", ReviewHistoryView.as_view(), name="review-history"),
]
