import pytest
from django.core.management import call_command

from apps.assessment.models import AssessmentBlueprint
from apps.content.services import build_coverage_report, validate_lesson_version
from apps.curriculum.models import ContentStatus, Lesson
from apps.exercises.models import Exercise, ExerciseType
from apps.vocabulary.models import LexicalEntry


@pytest.mark.django_db
def test_publish_full_curriculum_achieves_100pct_7x8_published_coverage():
    call_command("publish_full_curriculum")
    # Idempotency check
    call_command("publish_full_curriculum")

    cov = build_coverage_report()
    assert cov["totals"]["empty_cells"] == 0
    assert cov["totals"]["topics"] == 141
    assert cov["totals"]["lessons_published"] == 141

    # Every single cell in the 7 CEFR bands x 8 domains matrix has >= 1 published lesson,
    # and Grammar (GRA) has comprehensive multi-lesson coverage across every band (92 total).
    expected_gra_min = {
        "Pre-A1": 6,
        "A1": 15,
        "A2": 16,
        "B1": 17,
        "B2": 15,
        "C1": 13,
        "C2": 10,
    }
    total_gra = 0
    for band_row in cov["matrix"]:
        for cell in band_row["cells"]:
            assert cell["published_lessons"] >= 1, f"Missing published lesson in {band_row['band']} x {cell['domain']}"
            if cell["domain"] == "GRA":
                assert cell["published_lessons"] >= expected_gra_min[band_row["band"]]
                total_gra += cell["published_lessons"]
    assert total_gra == 92

    # Every published lesson version satisfies Lesson Definition of Done
    for lesson in Lesson.objects.select_related("published_version").all():
        assert lesson.status == ContentStatus.PUBLISHED
        assert lesson.published_version is not None
        val = validate_lesson_version(lesson.published_version)
        assert val["valid"] is True, f"{lesson.code} failed DoD: {val['errors']}"

    # Skill studios cover multiple levels
    assert Exercise.objects.filter(exercise_type=ExerciseType.LISTENING_COMPREHENSION).count() >= 7
    assert Exercise.objects.filter(exercise_type=ExerciseType.READING_COMPREHENSION).count() >= 7
    assert Exercise.objects.filter(exercise_type=ExerciseType.WRITING_RESPONSE).count() >= 6
    assert Exercise.objects.filter(exercise_type=ExerciseType.SPEAKING_RESPONSE).count() >= 6
    assert Exercise.objects.filter(exercise_type=ExerciseType.PRONUNCIATION_RECORDING).count() >= 4
    assert Exercise.objects.filter(exercise_type=ExerciseType.ROLE_PLAY).count() >= 5

    # Expanded vocabulary & level assessments (Diagnostic + 7 level assessments)
    assert LexicalEntry.objects.count() >= 400
    assert AssessmentBlueprint.objects.count() >= 8
