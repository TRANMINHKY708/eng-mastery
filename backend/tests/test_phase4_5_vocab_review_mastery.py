import uuid
from datetime import datetime, timezone

import pytest
from django.core.management import call_command

from apps.assessment.models import MasterySnapshot, SkillEvidence
from apps.assessment.services import recalculate_objective_mastery
from apps.curriculum.models import LearningObjective, Lesson
from apps.review.models import ReviewItem
from apps.review.scheduler import compute_next_schedule


def test_review_scheduler_deterministic_and_no_missed_day_penalty():
    t0 = datetime(2026, 12, 1, 8, 0, tzinfo=timezone.utc)
    r1 = compute_next_schedule(current_interval=0.0, current_ease=2.5, current_lapses=0, response="good", now=t0)
    assert r1.interval_days == 1.0
    assert r1.lapse_count == 0

    r2 = compute_next_schedule(current_interval=r1.interval_days, current_ease=r1.ease_factor, current_lapses=0, response="good", now=t0)
    assert r2.interval_days == 3.0

    r3 = compute_next_schedule(current_interval=r2.interval_days, current_ease=r2.ease_factor, current_lapses=0, response="easy", now=t0)
    assert r3.interval_days > r2.interval_days
    assert r3.ease_factor == 2.65

    # Lapse reduces interval and increases lapse_count; ease stays >= 1.3
    r_lapse = compute_next_schedule(current_interval=10.0, current_ease=1.4, current_lapses=2, response="again", now=t0)
    assert r_lapse.interval_days == 0.5
    assert r_lapse.lapse_count == 3
    assert r_lapse.ease_factor == 1.3
    assert r_lapse.status == "relearning"


@pytest.mark.django_db
def test_mastery_heuristic_distinguishes_completion_and_requires_two_sessions(create_user):
    call_command("seed_curriculum")
    user = create_user(username="mastery_learner")
    obj = LearningObjective.objects.first()

    # Single session high scores across R/U/A/T MUST NOT reach MASTERED
    for dim in ["R", "U", "A", "T"]:
        SkillEvidence.objects.create(
            user=user,
            skill="GRA",
            objective=obj,
            cognitive_dimension=dim,
            source_type="attempt",
            source_id=uuid.uuid4(),
            session_key="session-1",
            score=95.0,
        )
    snap1 = recalculate_objective_mastery(user, obj)
    assert snap1.score == 95.0
    assert snap1.distinct_sessions == 1
    assert snap1.status != MasterySnapshot.Status.MASTERED

    # Adding second distinct session evidence achieves MASTERED
    SkillEvidence.objects.create(
        user=user,
        skill="GRA",
        objective=obj,
        cognitive_dimension="T",
        source_type="review",
        source_id=uuid.uuid4(),
        session_key="session-2",
        score=90.0,
    )
    snap2 = recalculate_objective_mastery(user, obj)
    assert snap2.distinct_sessions == 2
    assert snap2.status == MasterySnapshot.Status.MASTERED


@pytest.mark.django_db
def test_vocabulary_multi_sense_search_and_review_persistence(api_client, create_user):
    call_command("seed_curriculum")
    call_command("seed_vocabulary")
    learner = create_user(username="vocab_learner")
    api_client.force_authenticate(user=learner)

    # Multi-sense entry 'book' (noun + verb)
    search_res = api_client.get("/api/v1/vocabulary/entries/?q=book")
    assert search_res.status_code == 200
    assert search_res.json()["count"] >= 1
    book_id = search_res.json()["results"][0]["id"]

    detail_res = api_client.get(f"/api/v1/vocabulary/entries/{book_id}/")
    assert detail_res.status_code == 200
    detail = detail_res.json()
    assert len(detail["senses"]) == 2
    assert len(detail["pronunciations"]) >= 2

    sense_id = detail["senses"][0]["id"]
    ans = api_client.post(
        f"/api/v1/vocabulary/review/{sense_id}/answer/",
        {"mode": "recall", "response": "good"},
        format="json",
    )
    assert ans.status_code == 200
    assert ans.json()["recall_score"] == 85.0
    assert ans.json()["interval_days"] == 1.0
    assert ReviewItem.objects.filter(user=learner, item_type="vocabulary", item_id=sense_id).exists()


@pytest.mark.django_db
def test_learning_path_and_review_queue_integration(api_client, create_user):
    call_command("seed_curriculum")
    learner = create_user(username="path_learner")
    api_client.force_authenticate(user=learner)

    path_res = api_client.get("/api/v1/learning/paths/current/")
    assert path_res.status_code == 200
    assert path_res.json()["starting_band_code"] == "Pre-A1"
    assert len(path_res.json()["items"]) >= 4

    # Complete first lesson -> enqueues review items for its objectives
    first_lesson = Lesson.objects.get(code="PREA1-GRA-001-L01")
    comp = api_client.post(f"/api/v1/learning/lessons/{first_lesson.id}/complete/")
    assert comp.status_code == 200

    queue = api_client.get("/api/v1/review/queue/")
    assert queue.status_code == 200
    assert queue.json()["due_count"] >= 2

    first_item_id = queue.json()["due"][0]["id"]
    ans = api_client.post(
        f"/api/v1/review/items/{first_item_id}/answer/",
        {"response": "good", "duration_seconds": 12},
        format="json",
    )
    assert ans.status_code == 200
    assert ans.json()["item"]["interval_days"] == 1.0

    prog = api_client.get("/api/v1/learning/progress/")
    assert prog.status_code == 200
    assert prog.json()["completion"]["completed_lessons"] == 1
    assert prog.json()["mastery"]["mastered_objectives"] == 0  # completion != mastery!
