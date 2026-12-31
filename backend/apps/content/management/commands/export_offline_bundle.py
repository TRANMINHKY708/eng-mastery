import json
from pathlib import Path

from django.conf import settings
from django.core.management.base import BaseCommand

from apps.assessment.models import AssessmentBlueprint
from apps.curriculum.models import (
    CEFRBand,
    ContentStatus,
    Domain,
    LEARNER_VISIBLE_STATUSES,
    Lesson,
    Prerequisite,
    Topic,
)
from apps.exercises.models import Exercise
from apps.vocabulary.models import LexicalEntry, LexicalRelation, WordFamily


class Command(BaseCommand):
    help = "Exports all published curriculum, exercises, skill studios, assessments, and vocabulary into compact offline JSON bundles for Android APK."

    def add_arguments(self, parser):
        parser.add_argument(
            "--out-dir",
            type=str,
            default="",
            help="Output directory for curriculum.json and vocabulary.json (defaults to frontend/public/offline-data).",
        )

    def handle(self, *args, **options):
        out_dir = (
            Path(options["out_dir"])
            if options["out_dir"]
            else Path(settings.BASE_DIR).parent / "frontend" / "public" / "offline-data"
        )
        out_dir.mkdir(parents=True, exist_ok=True)

        # 1. Bands & Domains
        bands = [
            {
                "id": str(b.id),
                "code": b.code,
                "name": b.name,
                "sequence": b.sequence,
                "descriptor_summary": b.descriptor_summary,
            }
            for b in CEFRBand.objects.order_by("sequence")
        ]
        domains = [
            {
                "id": str(d.id),
                "code": d.code,
                "name": d.name,
                "description": d.description,
                "sequence": d.sequence,
            }
            for d in Domain.objects.order_by("sequence", "code")
        ]

        # 2. Prerequisites map
        prereqs_by_target: dict[str, list[str]] = {}
        for src_code, dst_code in Prerequisite.objects.values_list("source_topic__code", "target_topic__code"):
            prereqs_by_target.setdefault(dst_code, []).append(src_code)

        # 3. Topics
        topics = []
        topics_qs = (
            Topic.objects.select_related("primary_domain")
            .prefetch_related("level_mappings__band", "objectives", "lessons")
            .order_by("level_mappings__band__sequence", "primary_domain__sequence", "code")
            .distinct()
        )
        seen_topic_ids = set()
        for t in topics_qs:
            if t.id in seen_topic_ids:
                continue
            seen_topic_ids.add(t.id)
            primary_map = t.level_mappings.filter(is_primary=True).select_related("band").first()
            pub_count = t.lessons.filter(
                status__in=LEARNER_VISIBLE_STATUSES, published_version__isnull=False
            ).count()
            topics.append(
                {
                    "id": str(t.id),
                    "code": t.code,
                    "title": t.title,
                    "description": t.description,
                    "primary_domain_code": t.primary_domain.code,
                    "primary_domain_name": t.primary_domain.name,
                    "primary_band_code": primary_map.band.code if primary_map else None,
                    "status": t.status,
                    "objectives": [
                        {"id": str(o.id), "code": o.code, "statement": o.statement}
                        for o in t.objectives.order_by("sequence", "code")
                    ],
                    "objectives_count": t.objectives.count(),
                    "published_lessons_count": pub_count,
                    "prerequisites": prereqs_by_target.get(t.code, []),
                }
            )

        # 4. Published Lessons (exact pedagogical order)
        lessons_qs = (
            Lesson.objects.filter(
                status__in=LEARNER_VISIBLE_STATUSES,
                published_version__isnull=False,
                published_version__status__in=LEARNER_VISIBLE_STATUSES,
            )
            .select_related("topic", "topic__primary_domain", "module", "module__band", "published_version")
            .prefetch_related(
                "published_version__blocks",
                "published_version__lesson_objectives__objective",
                "published_version__exercises",
            )
            .order_by("module__band__sequence", "topic__primary_domain__sequence", "sequence", "code")
            .distinct()
        )
        lessons = []
        seen_lesson_ids = set()
        for lesson in lessons_qs:
            if lesson.id in seen_lesson_ids:
                continue
            seen_lesson_ids.add(lesson.id)
            ver = lesson.published_version
            ex_list = list(ver.exercises.filter(status=ContentStatus.PUBLISHED).order_by("sequence"))
            lessons.append(
                {
                    "id": str(lesson.id),
                    "code": lesson.code,
                    "title": ver.title,
                    "topic": str(lesson.topic_id),
                    "topic_code": lesson.topic.code,
                    "topic_title": lesson.topic.title,
                    "domain_code": lesson.topic.primary_domain.code,
                    "band_code": lesson.module.band.code if lesson.module else None,
                    "estimated_minutes": lesson.estimated_minutes,
                    "sequence": lesson.sequence,
                    "status": lesson.status,
                    "published_version_number": ver.version_number,
                    "version": {
                        "id": str(ver.id),
                        "version_number": ver.version_number,
                        "title": ver.title,
                        "summary": ver.summary,
                        "language_policy": ver.language_policy,
                        "objectives": [
                            {
                                "id": str(lo.objective.id),
                                "code": lo.objective.code,
                                "statement": lo.objective.statement,
                            }
                            for lo in ver.lesson_objectives.select_related("objective").all()
                        ],
                        "blocks": [
                            {
                                "id": str(b.id),
                                "block_type": b.block_type,
                                "sequence": b.sequence,
                                "content": b.content,
                            }
                            for b in ver.blocks.order_by("sequence")
                        ],
                    },
                    "exercises": [{"id": str(e.id), "code": e.code, "title": e.title} for e in ex_list],
                }
            )

        # 5. All Published Exercises (Lessons + Skill Studios)
        exercises = []
        ex_qs = (
            Exercise.objects.filter(status=ContentStatus.PUBLISHED)
            .select_related("topic", "topic__primary_domain", "rubric")
            .prefetch_related("questions__objective", "rubric__criteria", "topic__level_mappings__band")
            .order_by("code")
        )
        for ex in ex_qs:
            band_code = None
            if ex.topic:
                pm = ex.topic.level_mappings.filter(is_primary=True).first()
                band_code = pm.band.code if pm else None
            rubric_data = None
            if ex.rubric:
                rubric_data = {
                    "id": str(ex.rubric.id),
                    "code": ex.rubric.code,
                    "name": ex.rubric.name,
                    "skill": ex.rubric.skill,
                    "criteria": [
                        {
                            "id": str(c.id),
                            "name": c.name,
                            "description": c.description,
                            "max_score": int(c.max_score),
                            "weight": float(c.weight),
                        }
                        for c in ex.rubric.criteria.order_by("sequence")
                    ],
                }
            exercises.append(
                {
                    "id": str(ex.id),
                    "code": ex.code,
                    "exercise_type": ex.exercise_type,
                    "title": ex.title,
                    "instructions": ex.instructions,
                    "payload": ex.payload,
                    "scoring_config": ex.scoring_config,
                    "topic_code": ex.topic.code if ex.topic else None,
                    "domain_code": ex.topic.primary_domain.code if ex.topic else None,
                    "band_code": band_code,
                    "rubric": rubric_data,
                    "questions": [
                        {
                            "id": str(q.id),
                            "sequence": q.sequence,
                            "question_type": q.question_type,
                            "prompt": q.prompt,
                            "payload": q.payload,
                            "answer_key": q.answer_key,
                            "points": float(q.points),
                            "explanation": q.explanation,
                            "objective_code": q.objective.code if q.objective else None,
                            "cognitive_dimension": q.cognitive_dimension,
                        }
                        for q in ex.questions.order_by("sequence")
                    ],
                }
            )

        # 6. Assessments
        assessments = []
        for bp in (
            AssessmentBlueprint.objects.filter(status=ContentStatus.PUBLISHED)
            .select_related("level")
            .prefetch_related("items__question", "items__exercise", "items__target_band")
            .order_by("code")
        ):
            assessments.append(
                {
                    "id": str(bp.id),
                    "code": bp.code,
                    "title": bp.title,
                    "description": bp.description,
                    "assessment_type": bp.assessment_type,
                    "level_code": bp.level.code if bp.level else None,
                    "config": bp.config,
                    "items": [
                        {
                            "id": str(it.id),
                            "sequence": it.sequence,
                            "weight": float(it.weight),
                            "skill": it.skill,
                            "target_band_code": it.target_band.code if it.target_band else None,
                            "exercise_id": str(it.exercise_id) if it.exercise_id else None,
                            "question_id": str(it.question_id) if it.question_id else None,
                        }
                        for it in bp.items.order_by("sequence")
                    ],
                }
            )

        curriculum_bundle = {
            "version": "1.0.0",
            "bands": bands,
            "domains": domains,
            "topics": topics,
            "lessons": lessons,
            "exercises": exercises,
            "assessments": assessments,
        }
        cur_path = out_dir / "curriculum.json"
        cur_path.write_text(
            json.dumps(curriculum_bundle, ensure_ascii=False, separators=(",", ":")),
            encoding="utf-8",
        )

        # 7. Compact Vocabulary Knowledge Base (all 8,739 entries / 9,868 senses / 16,546 IPAs)
        rel_by_sense: dict[str, list] = {}
        for r in LexicalRelation.objects.select_related("target_sense__entry").all():
            rel_by_sense.setdefault(str(r.source_sense_id), []).append(
                [r.relation_type, r.target_sense.entry.lemma, r.target_sense.gloss_vi]
            )

        wf_by_entry: dict[str, list] = {}
        for wf in WordFamily.objects.select_related("member_entry").all():
            wf_by_entry.setdefault(str(wf.root_entry_id), []).append(
                [wf.member_entry.lemma, wf.relation_type]
            )

        vocab_entries = []
        entries_qs = (
            LexicalEntry.objects.filter(status=ContentStatus.PUBLISHED)
            .prefetch_related(
                "pronunciations",
                "senses__level",
                "senses__topic",
                "senses__examples",
                "senses__collocations",
            )
            .order_by("normalized_lemma")
        )
        for e in entries_qs:
            prons = {p.accent: p.ipa for p in e.pronunciations.all()}
            senses_compact = []
            for s in e.senses.order_by("sense_number"):
                exs = [[ex.sentence, ex.translation_vi] for ex in s.examples.all()[:2]]
                cols = [[c.phrase, c.pattern, c.meaning] for c in s.collocations.all()[:3]]
                senses_compact.append(
                    {
                        "id": str(s.id),
                        "n": s.sense_number,
                        "p": s.part_of_speech,
                        "lv": s.level.code if s.level else None,
                        "tc": s.topic.code if s.topic else None,
                        "vi": s.gloss_vi,
                        "en": s.definition_en,
                        "reg": s.register,
                        "nt": s.usage_note,
                        "ex": exs,
                        "col": cols,
                        "rel": rel_by_sense.get(str(s.id), []),
                    }
                )
            vocab_entries.append(
                {
                    "id": str(e.id),
                    "l": e.lemma,
                    "f": e.frequency_band,
                    "us": prons.get("en-US", ""),
                    "gb": prons.get("en-GB", ""),
                    "src": e.source or "English Mastery / Open CEFR Profiles",
                    "lic": e.license_type or "Original / CC BY-SA 4.0 / MIT",
                    "wf": wf_by_entry.get(str(e.id), []),
                    "s": senses_compact,
                }
            )

        vocab_path = out_dir / "vocabulary.json"
        vocab_path.write_text(
            json.dumps({"entries": vocab_entries}, ensure_ascii=False, separators=(",", ":")),
            encoding="utf-8",
        )

        self.stdout.write(
            self.style.SUCCESS(
                f"Offline bundle exported cleanly!\n"
                f"  curriculum.json: {cur_path.stat().st_size / 1024:.1f} KB "
                f"(lessons={len(lessons)}, topics={len(topics)}, exercises={len(exercises)}, assessments={len(assessments)})\n"
                f"  vocabulary.json: {vocab_path.stat().st_size / 1024:.1f} KB "
                f"(entries={len(vocab_entries)})"
            )
        )
