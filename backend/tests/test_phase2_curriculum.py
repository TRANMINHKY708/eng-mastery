import pytest
from django.core.exceptions import ValidationError
from django.core.management import call_command

from apps.curriculum.models import (
    CEFRBand,
    ContentStatus,
    Domain,
    Topic,
)
from apps.curriculum.services import add_prerequisite


@pytest.mark.django_db
def test_seed_curriculum_populates_7_bands_8_domains_and_is_idempotent():
    call_command("seed_curriculum")
    count_topics_1 = Topic.objects.count()
    call_command("seed_curriculum")

    assert CEFRBand.objects.count() == 7
    assert Domain.objects.count() == 8
    assert Topic.objects.count() == count_topics_1
    assert Topic.objects.count() >= 56  # all 7 x 8 cells covered


@pytest.mark.django_db
def test_prerequisite_cycle_detection_blocks_cycles(api_client, create_user):
    call_command("seed_curriculum")
    t1 = Topic.objects.get(code="PREA1-GRA-001")
    Topic.objects.get(code="PREA1-GRA-002")
    t3 = Topic.objects.get(code="A1-GRA-001")
    # Seed already has t1 -> t2 -> t3. Adding t3 -> t1 must fail!
    with pytest.raises(ValidationError):
        add_prerequisite(t3, t1, rationale="Cycle test")

    # Also test via Admin API
    admin = create_user(username="admin_cyc", roles=("ADMIN",))
    api_client.force_authenticate(user=admin)
    res = api_client.post(
        "/api/v1/admin/curriculum/prerequisites/",
        {"source_topic": str(t3.id), "target_topic": str(t1.id), "rationale": "Cycle"},
        format="json",
    )
    assert res.status_code == 400
    assert res.json()["error"]["code"] == "PREREQUISITE_CYCLE_ERROR"


@pytest.mark.django_db
def test_draft_invisible_to_learner_and_publish_workflow_with_immutability(api_client, create_user):
    call_command("seed_curriculum")
    learner = create_user(username="learner_p2", roles=("LEARNER",))
    editor = create_user(username="editor_p2", roles=("CONTENT_EDITOR",))
    admin = create_user(username="admin_p2", roles=("ADMIN",))

    topic = Topic.objects.get(code="A1-VOC-001")
    # Create draft lesson as editor
    api_client.force_authenticate(user=editor)
    lesson_res = api_client.post(
        "/api/v1/admin/curriculum/lessons/",
        {"code": "A1-VOC-001-L01", "topic": str(topic.id), "estimated_minutes": 15},
        format="json",
    )
    assert lesson_res.status_code == 201
    lesson_id = lesson_res.json()["id"]

    obj_ids = [str(o.id) for o in topic.objectives.all()]
    ver_res = api_client.post(
        f"/api/v1/admin/lessons/{lesson_id}/versions/",
        {
            "title": "Family & Daily Routines",
            "summary": "Core A1 vocabulary for family and routines.",
            "language_policy": "vi_first",
            "objective_ids": obj_ids,
        },
        format="json",
    )
    assert ver_res.status_code == 201
    version_id = ver_res.json()["id"]

    # Draft must be invisible to learner
    api_client.force_authenticate(user=learner)
    assert api_client.get(f"/api/v1/curriculum/lessons/{lesson_id}/").status_code == 404
    # Learner cannot access admin studio
    assert api_client.get("/api/v1/admin/coverage/").status_code == 403

    # Editor adds required Definition of Done blocks
    api_client.force_authenticate(user=editor)
    blocks_payloads = [
        ("paragraph", 1, {"text_vi": "Từ vựng về gia đình và thói quen hằng ngày.", "text_en": "Family and daily routines."}),
        ("example", 2, {"text": "I have breakfast with my family at 7 a.m.", "translation_vi": "Tôi ăn sáng cùng gia đình lúc 7 giờ."}),
        ("example", 3, {"text": "My sister goes to work by bus.", "translation_vi": "Chị gái tôi đi làm bằng xe buýt."}),
        ("example", 4, {"text": "We cook dinner together.", "translation_vi": "Chúng tôi nấu bữa tối cùng nhau."}),
        ("common_errors", 5, {"items": [{"wrong": "I eat a breakfast.", "correct": "I have breakfast.", "explanation": "No article before breakfast in general routine."}]}),
        ("transfer_task", 6, {"prompt": "Describe 3 daily routines of your family."}),
    ]
    for btype, seq, content in blocks_payloads:
        b_res = api_client.post(
            f"/api/v1/admin/lesson-versions/{version_id}/blocks/",
            {"block_type": btype, "sequence": seq, "content": content},
            format="json",
        )
        assert b_res.status_code == 201

    val_res = api_client.post(f"/api/v1/admin/lesson-versions/{version_id}/validate/")
    assert val_res.status_code == 200
    assert val_res.json()["valid"] is True

    # Editor submits for review
    sub_res = api_client.post(f"/api/v1/admin/lesson-versions/{version_id}/submit-review/")
    assert sub_res.status_code == 200
    assert sub_res.json()["status"] == ContentStatus.REVIEWED

    # Editor CANNOT approve/publish (Admin only!)
    assert api_client.post(f"/api/v1/admin/lesson-versions/{version_id}/approve/").status_code == 403

    # Admin approves and publishes
    api_client.force_authenticate(user=admin)
    app_res = api_client.post(
        f"/api/v1/admin/lesson-versions/{version_id}/approve/",
        {"comments": "Looks accurate."},
        format="json",
    )
    assert app_res.status_code == 200
    assert app_res.json()["status"] == ContentStatus.APPROVED

    pub_res = api_client.post(f"/api/v1/admin/lesson-versions/{version_id}/publish/")
    assert pub_res.status_code == 200
    assert pub_res.json()["status"] == ContentStatus.PUBLISHED

    # Published version is now IMMUTABLE
    mutate_res = api_client.patch(
        f"/api/v1/admin/lesson-versions/{version_id}/",
        {"title": "Illegal In-Place Edit"},
        format="json",
    )
    assert mutate_res.status_code == 409
    assert mutate_res.json()["error"]["code"] == "VERSION_IMMUTABLE"

    # Learner can now view published lesson
    api_client.force_authenticate(user=learner)
    l_res = api_client.get(f"/api/v1/curriculum/lessons/{lesson_id}/")
    assert l_res.status_code == 200
    assert l_res.json()["version"]["version_number"] == 1

    # Coverage report truthfully reflects counts
    api_client.force_authenticate(user=admin)
    cov_res = api_client.get("/api/v1/admin/coverage/")
    assert cov_res.status_code == 200
    assert cov_res.json()["totals"]["empty_cells"] == 0
    assert cov_res.json()["totals"]["lessons_published"] >= 5
