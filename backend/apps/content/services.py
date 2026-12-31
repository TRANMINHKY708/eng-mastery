from typing import Any

from django.core.exceptions import ValidationError
from django.db import transaction
from django.utils import timezone

from apps.common.audit import log_audit_event
from apps.content.models import ContentReview, PublicationEvent
from apps.curriculum.models import (
    CEFRBand,
    ContentStatus,
    Domain,
    Lesson,
    LessonBlock,
    LessonVersion,
    Prerequisite,
    Topic,
)
from apps.media.models import Resource


def validate_lesson_version(version: LessonVersion) -> dict[str, Any]:
    """Validates Lesson Definition of Done before review/publish."""
    errors: list[str] = []
    warnings: list[str] = []

    if not version.title.strip():
        errors.append("Lesson version must have a title.")
    if not version.summary.strip():
        warnings.append("Lesson summary is empty.")

    obj_count = version.lesson_objectives.count()
    if obj_count < 2 or obj_count > 6:
        errors.append(f"Lesson must map 2 to 6 measurable learning objectives (found {obj_count}).")

    blocks = list(version.blocks.select_related("resource").all())
    explanation_blocks = [
        b for b in blocks if b.block_type in {LessonBlock.BlockType.PARAGRAPH, LessonBlock.BlockType.TABLE}
    ]
    if not explanation_blocks:
        errors.append("Lesson must contain at least one explanation (paragraph or table) block.")

    example_blocks = [b for b in blocks if b.block_type == LessonBlock.BlockType.EXAMPLE]
    if len(example_blocks) < 3:
        errors.append(f"Lesson must include at least 3 worked examples (found {len(example_blocks)}).")

    common_error_blocks = [b for b in blocks if b.block_type == LessonBlock.BlockType.COMMON_ERRORS]
    if not common_error_blocks:
        errors.append("Lesson must include a common errors & corrections block.")

    exercise_count = version.exercises.count() if hasattr(version, "exercises") else 0
    transfer_blocks = [b for b in blocks if b.block_type == LessonBlock.BlockType.TRANSFER_TASK]
    exercise_ref_blocks = [b for b in blocks if b.block_type == LessonBlock.BlockType.EXERCISE_REF]
    if exercise_count == 0 and not transfer_blocks and not exercise_ref_blocks:
        errors.append("Lesson must include at least one practice/assessment exercise or transfer task.")

    for b in blocks:
        if b.resource and not b.resource.has_valid_rights():
            errors.append(
                f"Attached resource '{b.resource.title}' is missing license/rights metadata and cannot be published."
            )

    if not version.lesson.topic.level_mappings.exists():
        errors.append("Parent topic must have at least one CEFR band mapping with rationale.")

    return {
        "valid": len(errors) == 0,
        "errors": errors,
        "warnings": warnings,
        "checks": {
            "objectives_count": obj_count,
            "examples_count": len(example_blocks),
            "common_errors_count": len(common_error_blocks),
            "exercises_count": exercise_count,
            "transfer_tasks_count": len(transfer_blocks),
        },
    }


@transaction.atomic
def submit_for_review(version: LessonVersion, actor) -> LessonVersion:
    if version.status not in {ContentStatus.DRAFT, ContentStatus.OUTLINED}:
        raise ValidationError(f"Only DRAFT/OUTLINED versions can be submitted for review (current: {version.status}).")
    validation = validate_lesson_version(version)
    if not validation["valid"]:
        raise ValidationError("; ".join(validation["errors"]))

    version.status = ContentStatus.REVIEWED
    version.save(update_fields=["status", "updated_at"])
    PublicationEvent.objects.create(
        lesson_version=version,
        actor=actor,
        action=PublicationEvent.Action.SUBMITTED_REVIEW,
        metadata={"validation": validation["checks"]},
    )
    log_audit_event(
        actor=actor,
        action="lesson_version.submitted_review",
        object_type="LessonVersion",
        object_id=str(version.id),
    )
    return version


@transaction.atomic
def approve_version(
    version: LessonVersion,
    reviewer,
    comments: str = "",
    checklist: dict[str, Any] | None = None,
) -> LessonVersion:
    if version.status != ContentStatus.REVIEWED:
        raise ValidationError(f"Only REVIEWED versions can be approved (current: {version.status}).")
    version.status = ContentStatus.APPROVED
    version.reviewer = reviewer
    version.save(update_fields=["status", "reviewer", "updated_at"])
    ContentReview.objects.create(
        lesson_version=version,
        reviewer=reviewer,
        decision=ContentReview.Decision.APPROVED,
        comments=comments,
        checklist=checklist or {},
    )
    PublicationEvent.objects.create(
        lesson_version=version,
        actor=reviewer,
        action=PublicationEvent.Action.APPROVED,
        metadata={"comments": comments},
    )
    log_audit_event(
        actor=reviewer,
        action="lesson_version.approved",
        object_type="LessonVersion",
        object_id=str(version.id),
    )
    return version


@transaction.atomic
def publish_version(version: LessonVersion, actor) -> LessonVersion:
    if version.status != ContentStatus.APPROVED:
        raise ValidationError(f"Only APPROVED versions can be published (current: {version.status}).")
    validation = validate_lesson_version(version)
    if not validation["valid"]:
        raise ValidationError("; ".join(validation["errors"]))

    now = timezone.now()
    version.status = ContentStatus.PUBLISHED
    version.published_at = now
    version.save(update_fields=["status", "published_at", "updated_at"])

    lesson = version.lesson
    lesson.published_version = version
    lesson.status = ContentStatus.PUBLISHED
    lesson.save(update_fields=["published_version", "status", "updated_at"])

    topic = lesson.topic
    if topic.status not in {ContentStatus.PUBLISHED, ContentStatus.VERIFIED}:
        topic.status = ContentStatus.PUBLISHED
        topic.save(update_fields=["status", "updated_at"])

    PublicationEvent.objects.create(
        lesson_version=version,
        actor=actor,
        action=PublicationEvent.Action.PUBLISHED,
        metadata={"lesson_code": lesson.code, "version_number": version.version_number},
    )
    log_audit_event(
        actor=actor,
        action="lesson_version.published",
        object_type="LessonVersion",
        object_id=str(version.id),
        metadata={"lesson_code": lesson.code, "version_number": version.version_number},
    )
    return version


@transaction.atomic
def unpublish_version(version: LessonVersion, actor, rollback_version: LessonVersion | None = None) -> Lesson:
    lesson = version.lesson
    if rollback_version and rollback_version.lesson_id == lesson.id and rollback_version.status in {
        ContentStatus.PUBLISHED,
        ContentStatus.VERIFIED,
    }:
        lesson.published_version = rollback_version
        lesson.status = rollback_version.status
        action = PublicationEvent.Action.ROLLED_BACK
        meta = {"rolled_back_to": rollback_version.version_number}
    else:
        lesson.published_version = None
        lesson.status = ContentStatus.DRAFT
        action = PublicationEvent.Action.UNPUBLISHED
        meta = {"unpublished_version": version.version_number}
    lesson.save(update_fields=["published_version", "status", "updated_at"])

    PublicationEvent.objects.create(
        lesson_version=version,
        actor=actor,
        action=action,
        metadata=meta,
    )
    log_audit_event(
        actor=actor,
        action=f"lesson_version.{action}",
        object_type="LessonVersion",
        object_id=str(version.id),
        metadata=meta,
    )
    return lesson


def build_coverage_report() -> dict[str, Any]:
    bands = list(CEFRBand.objects.all().order_by("sequence"))
    domains = list(Domain.objects.all().order_by("sequence", "code"))
    topics = list(
        Topic.objects.select_related("primary_domain")
        .prefetch_related("level_mappings__band", "objectives", "lessons")
        .all()
    )

    matrix: list[dict[str, Any]] = []
    totals = {
        "topics": len(topics),
        "objectives": 0,
        "lessons_total": 0,
        "lessons_published": 0,
        "lessons_verified": 0,
        "lessons_draft_or_in_progress": 0,
        "empty_cells": 0,
    }

    for band in bands:
        band_cells: list[dict[str, Any]] = []
        for domain in domains:
            cell_topics = [
                t
                for t in topics
                if t.primary_domain_id == domain.id
                and any(m.band_id == band.id and m.is_primary for m in t.level_mappings.all())
            ]
            obj_count = sum(len(t.objectives.all()) for t in cell_topics)
            cell_lessons = [lesson for t in cell_topics for lesson in t.lessons.all()]
            status_counts = {s: 0 for s in ContentStatus.values}
            for lesson in cell_lessons:
                status_counts[lesson.status] = status_counts.get(lesson.status, 0) + 1
            published_count = status_counts[ContentStatus.PUBLISHED] + status_counts[ContentStatus.VERIFIED]

            totals["objectives"] += obj_count
            totals["lessons_total"] += len(cell_lessons)
            totals["lessons_published"] += status_counts[ContentStatus.PUBLISHED]
            totals["lessons_verified"] += status_counts[ContentStatus.VERIFIED]
            totals["lessons_draft_or_in_progress"] += len(cell_lessons) - published_count
            if len(cell_topics) == 0:
                totals["empty_cells"] += 1

            band_cells.append(
                {
                    "band": band.code,
                    "domain": domain.code,
                    "topics_count": len(cell_topics),
                    "objectives_count": obj_count,
                    "lessons_total": len(cell_lessons),
                    "published_lessons": published_count,
                    "status_breakdown": {k: v for k, v in status_counts.items() if v > 0},
                }
            )
        matrix.append({"band": band.code, "band_name": band.name, "cells": band_cells})

    return {
        "generated_at": timezone.now().isoformat(),
        "truthfulness_notice": (
            "Catalogued topics are not counted as published lessons. Only PUBLISHED and VERIFIED "
            "lessons are available in the learner path."
        ),
        "totals": totals,
        "matrix": matrix,
    }


def build_quality_report() -> dict[str, Any]:
    topics_without_objectives = list(
        Topic.objects.filter(objectives__isnull=True).values("code", "title")
    )
    topics_without_rationale = list(
        Topic.objects.filter(level_mappings__isnull=True).values("code", "title")
    )
    resources_missing_rights = [
        {"id": str(r.id), "title": r.title, "resource_type": r.resource_type}
        for r in Resource.objects.all()
        if not r.has_valid_rights()
    ]
    versions_pending_review = list(
        LessonVersion.objects.filter(status=ContentStatus.REVIEWED)
        .select_related("lesson")
        .values("id", "lesson__code", "version_number", "title")
    )
    coverage = build_coverage_report()
    empty_cells = [
        {"band": row["band"], "domain": cell["domain"]}
        for row in coverage["matrix"]
        for cell in row["cells"]
        if cell["topics_count"] == 0
    ]

    return {
        "generated_at": timezone.now().isoformat(),
        "prerequisite_edges_count": Prerequisite.objects.count(),
        "empty_domain_cells": empty_cells,
        "topics_without_objectives": topics_without_objectives,
        "topics_without_level_mapping": topics_without_rationale,
        "resources_missing_rights": resources_missing_rights,
        "versions_pending_review": versions_pending_review,
    }
