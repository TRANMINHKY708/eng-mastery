from django.core.management.base import BaseCommand
from django.db import transaction

from apps.assessment.models import AssessmentBlueprint, AssessmentBlueprintItem
from apps.curriculum.models import CEFRBand, ContentStatus
from apps.exercises.models import Exercise, Question


class Command(BaseCommand):
    help = "Idempotently seeds the multi-skill Diagnostic Placement Blueprint and starter Progress Assessment."

    @transaction.atomic
    def handle(self, *args, **options):
        bands = {b.code: b for b in CEFRBand.objects.all()}
        bp, _ = AssessmentBlueprint.objects.update_or_create(
            code="DIAGNOSTIC-PLACEMENT-V1",
            version=1,
            defaults={
                "title": "Optional Skill-Specific Placement Diagnostic",
                "description": (
                    "Samples Grammar, Listening, and Reading across levels to recommend per-skill starting points. "
                    "Internal learning estimate only — NOT an official CEFR exam."
                ),
                "assessment_type": AssessmentBlueprint.AssessmentType.DIAGNOSTIC,
                "config": {"timed": False, "skills_sampled": ["GRA", "LIS", "REA"]},
                "status": ContentStatus.PUBLISHED,
            },
        )

        # Attach real questions from seeded exercises spanning Pre-A1, A1, B1, B2 across GRA, LIS, REA
        item_sources = [
            ("PREA1-GRA-001-EX01", 1, "GRA", "Pre-A1"),
            ("A1-GRA-001-EX01", 1, "GRA", "A1"),
            ("B1-GRA-001-EX01", 1, "GRA", "B1"),
            ("B2-GRA-001-EX01", 1, "GRA", "B2"),
            ("LIS-A1-001", 1, "LIS", "A1"),
            ("LIS-A1-001", 2, "LIS", "A1"),
            ("REA-B1-001", 1, "REA", "B1"),
            ("REA-B1-001", 2, "REA", "B1"),
        ]
        bp.items.all().delete()
        seq = 1
        for ex_code, q_seq, skill, band_code in item_sources:
            ex = Exercise.objects.filter(code=ex_code).first()
            if not ex:
                continue
            q = Question.objects.filter(exercise=ex, sequence=q_seq).first()
            if not q:
                continue
            AssessmentBlueprintItem.objects.create(
                blueprint=bp,
                exercise=ex,
                question=q,
                sequence=seq,
                weight=1.0,
                skill=skill,
                target_band=bands.get(band_code),
                objective=q.objective,
            )
            seq += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Seeded assessment blueprint {bp.code} v{bp.version} with {bp.items.count()} items."
            )
        )
