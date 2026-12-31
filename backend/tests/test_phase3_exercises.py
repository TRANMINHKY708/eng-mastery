import pytest
from django.core.management import call_command

from apps.curriculum.models import Lesson
from apps.exercises.models import Exercise
from apps.learning.models import ExerciseAttempt, LessonProgress


@pytest.mark.django_db
def test_no_answer_key_leakage_before_submission(api_client, create_user):
    call_command("seed_curriculum")
    call_command("seed_exercises")
    learner = create_user(username="learner_p3")
    api_client.force_authenticate(user=learner)

    ex = Exercise.objects.get(code="A1-GRA-001-EX01")
    res = api_client.get(f"/api/v1/exercises/{ex.id}/")
    assert res.status_code == 200
    body = res.json()
    assert len(body["questions"]) == 4
    for q in body["questions"]:
        assert "answer_key" not in q
        assert "explanation" not in q
        assert "correct_option" not in str(q)
        assert "accepted_answers" not in str(q)


@pytest.mark.django_db
def test_objective_grading_immutable_attempts_and_retake_history(api_client, create_user):
    call_command("seed_curriculum")
    call_command("seed_exercises")
    learner_a = create_user(username="learner_p3_a")
    learner_b = create_user(username="learner_p3_b")
    api_client.force_authenticate(user=learner_a)

    ex = Exercise.objects.get(code="A1-GRA-001-EX01")
    qs = list(ex.questions.order_by("sequence"))

    # Attempt 1: partially wrong
    att1_res = api_client.post(f"/api/v1/exercises/{ex.id}/attempts/")
    assert att1_res.status_code == 201
    att1_id = att1_res.json()["id"]
    assert att1_res.json()["attempt_number"] == 1

    # Result before submit must be blocked
    assert api_client.get(f"/api/v1/attempts/{att1_id}/result/").status_code == 400

    submit1 = api_client.post(
        f"/api/v1/attempts/{att1_id}/submit/",
        {
            "answers": [
                {"question_id": str(qs[0].id), "response": {"selected": "are"}},
                {"question_id": str(qs[1].id), "response": {"text": "is not"}},
                {"question_id": str(qs[2].id), "response": {"value": True}},  # wrong
                {"question_id": str(qs[3].id), "response": {"pairs": {"I": "am", "He": "is", "They": "are"}}},
            ]
        },
        format="json",
    )
    assert submit1.status_code == 200
    assert submit1.json()["score"] == 4.0
    assert submit1.json()["max_score"] == 5.0
    assert len(submit1.json()["feedback"]) == 4

    # Idempotent re-submission returns same immutable score
    submit1_again = api_client.post(
        f"/api/v1/attempts/{att1_id}/submit/",
        {"answers": [{"question_id": str(qs[2].id), "response": {"value": False}}]},
        format="json",
    )
    assert submit1_again.status_code == 200
    assert submit1_again.json()["score"] == 4.0

    # Modifying submitted attempt is blocked (409)
    patch_res = api_client.patch(f"/api/v1/attempts/{att1_id}/", {"answers": []}, format="json")
    assert patch_res.status_code == 409

    # Attempt 2 (retake): perfect score; Attempt 1 preserved!
    att2_res = api_client.post(f"/api/v1/exercises/{ex.id}/attempts/")
    assert att2_res.status_code == 201
    att2_id = att2_res.json()["id"]
    assert att2_res.json()["attempt_number"] == 2
    submit2 = api_client.post(
        f"/api/v1/attempts/{att2_id}/submit/",
        {
            "answers": [
                {"question_id": str(qs[0].id), "response": {"selected": "are"}},
                {"question_id": str(qs[1].id), "response": {"text": "ISN'T"}},  # case-insensitive
                {"question_id": str(qs[2].id), "response": {"value": False}},
                {"question_id": str(qs[3].id), "response": {"pairs": {"I": "am", "He": "is", "They": "are"}}},
            ]
        },
        format="json",
    )
    assert submit2.status_code == 200
    assert submit2.json()["score"] == 5.0

    hist = api_client.get(f"/api/v1/attempts/{att2_id}/history/")
    assert hist.status_code == 200
    assert len(hist.json()["results"]) == 2
    assert ExerciseAttempt.objects.filter(user=learner_a, exercise=ex).count() == 2

    # User B cannot read User A's attempt result
    api_client.force_authenticate(user=learner_b)
    assert api_client.get(f"/api/v1/attempts/{att1_id}/result/").status_code == 404


@pytest.mark.django_db
def test_lesson_save_resume_and_completion(api_client, create_user):
    call_command("seed_curriculum")
    learner = create_user(username="learner_resume")
    api_client.force_authenticate(user=learner)

    lesson = Lesson.objects.get(code="PREA1-GRA-001-L01")
    first_block = lesson.published_version.blocks.first()

    start = api_client.post(f"/api/v1/learning/lessons/{lesson.id}/start/")
    assert start.status_code == 200
    assert start.json()["status"] == LessonProgress.Status.IN_PROGRESS

    prog = api_client.patch(
        f"/api/v1/learning/lessons/{lesson.id}/progress/",
        {"last_position": {"block_index": 2, "scroll_pct": 45}, "completed_block_id": str(first_block.id)},
        format="json",
    )
    assert prog.status_code == 200
    assert str(first_block.id) in prog.json()["completed_block_ids"]

    resume = api_client.get(f"/api/v1/learning/lessons/{lesson.id}/resume/")
    assert resume.status_code == 200
    assert resume.json()["progress"]["last_position"]["block_index"] == 2

    comp = api_client.post(f"/api/v1/learning/lessons/{lesson.id}/complete/")
    assert comp.status_code == 200
    assert comp.json()["status"] == LessonProgress.Status.COMPLETED
