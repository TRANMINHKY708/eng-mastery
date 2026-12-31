from django.db import transaction
from django.utils import timezone

from apps.review.models import ReviewEvent, ReviewItem
from apps.review.scheduler import SCHEDULER_VERSION, compute_next_schedule


def ensure_review_items_for_lesson(user, lesson_version) -> list[ReviewItem]:
    created_items: list[ReviewItem] = []
    now = timezone.now()
    for lo in lesson_version.lesson_objectives.select_related("objective").all():
        obj = lo.objective
        item, _ = ReviewItem.objects.get_or_create(
            user=user,
            item_type=ReviewItem.ItemType.OBJECTIVE,
            item_id=obj.id,
            defaults={
                "label": f"{obj.code}: {obj.statement[:120]}",
                "prompt_data": {
                    "objective_code": obj.code,
                    "statement": obj.statement,
                    "lesson_title": lesson_version.title,
                    "lesson_id": str(lesson_version.lesson_id),
                },
                "due_at": now,
                "scheduler_version": SCHEDULER_VERSION,
            },
        )
        created_items.append(item)
    return created_items


@transaction.atomic
def record_review_response(review_item: ReviewItem, response: str, duration_seconds: int = 0) -> ReviewEvent:
    now = timezone.now()
    interval_before = review_item.interval_days
    result = compute_next_schedule(
        current_interval=review_item.interval_days,
        current_ease=review_item.ease_factor,
        current_lapses=review_item.lapse_count,
        response=response,
        now=now,
    )
    review_item.interval_days = result.interval_days
    review_item.ease_factor = result.ease_factor
    review_item.lapse_count = result.lapse_count
    review_item.due_at = result.due_at
    review_item.status = result.status
    review_item.review_count += 1
    review_item.scheduler_version = result.scheduler_version
    review_item.save()

    event = ReviewEvent.objects.create(
        review_item=review_item,
        response=response.strip().lower(),
        duration_seconds=max(0, int(duration_seconds or 0)),
        reviewed_at=now,
        outcome=result.outcome,
        interval_before=interval_before,
        interval_after=result.interval_days,
    )

    # Update retention mastery evidence when objective review occurs
    if review_item.item_type == ReviewItem.ItemType.OBJECTIVE:
        try:
            from apps.assessment.services import record_retention_evidence

            score_map = {"again": 25.0, "hard": 65.0, "good": 88.0, "easy": 100.0}
            record_retention_evidence(
                user=review_item.user,
                objective_id=review_item.item_id,
                score=score_map.get(response.strip().lower(), 70.0),
                source_id=event.id,
            )
        except Exception:
            pass

    return event
