from collections import deque
from typing import Any

from django.core.exceptions import ValidationError
from django.db import transaction

from apps.curriculum.models import (
    ContentStatus,
    Lesson,
    LessonBlock,
    LessonObjective,
    LessonVersion,
    Prerequisite,
    Topic,
)


def validate_block_content(block_type: str, content: dict[str, Any]) -> None:
    if not isinstance(content, dict):
        raise ValidationError("Block content must be a JSON object.")

    if block_type == LessonBlock.BlockType.HEADING:
        if not str(content.get("text", "")).strip():
            raise ValidationError("Heading block requires non-empty 'text'.")
    elif block_type == LessonBlock.BlockType.PARAGRAPH:
        if not str(content.get("text_en", "")).strip() and not str(content.get("text_vi", "")).strip() and not str(content.get("text", "")).strip():
            raise ValidationError("Paragraph block requires 'text', 'text_en', or 'text_vi'.")
    elif block_type == LessonBlock.BlockType.EXAMPLE:
        if not str(content.get("text", "")).strip():
            raise ValidationError("Example block requires non-empty English 'text'.")
    elif block_type == LessonBlock.BlockType.TABLE:
        headers = content.get("headers")
        rows = content.get("rows")
        if not isinstance(headers, list) or not headers or not isinstance(rows, list):
            raise ValidationError("Table block requires non-empty 'headers' list and 'rows' list.")
    elif block_type == LessonBlock.BlockType.CALLOUT:
        if not str(content.get("body", "")).strip():
            raise ValidationError("Callout block requires non-empty 'body'.")
    elif block_type == LessonBlock.BlockType.COMMON_ERRORS:
        items = content.get("items")
        if not isinstance(items, list) or not items:
            raise ValidationError("Common errors block requires a non-empty 'items' list.")
        for item in items:
            if not isinstance(item, dict) or not item.get("wrong") or not item.get("correct"):
                raise ValidationError("Each common error item requires 'wrong' and 'correct'.")
    elif block_type == LessonBlock.BlockType.VOCABULARY_NOTE:
        if not str(content.get("term", "")).strip():
            raise ValidationError("Vocabulary note block requires 'term'.")
    elif block_type == LessonBlock.BlockType.TRANSFER_TASK:
        if not str(content.get("prompt", "")).strip():
            raise ValidationError("Transfer task block requires 'prompt'.")
    elif block_type in {LessonBlock.BlockType.AUDIO, LessonBlock.BlockType.IMAGE, LessonBlock.BlockType.VIDEO_LINK}:
        if not content.get("caption") and not content.get("url") and not content.get("transcript"):
            raise ValidationError(f"{block_type} block requires at least 'caption', 'url', or 'transcript'.")


def has_path(start_topic_id, target_topic_id) -> bool:
    """Returns True if there is a directed prerequisite path from start_topic_id to target_topic_id."""
    if start_topic_id == target_topic_id:
        return True
    adj: dict[str, list[str]] = {}
    for src, dst in Prerequisite.objects.values_list("source_topic_id", "target_topic_id"):
        adj.setdefault(str(src), []).append(str(dst))

    visited = {str(start_topic_id)}
    queue = deque([str(start_topic_id)])
    target_str = str(target_topic_id)
    while queue:
        node = queue.popleft()
        for nxt in adj.get(node, []):
            if nxt == target_str:
                return True
            if nxt not in visited:
                visited.add(nxt)
                queue.append(nxt)
    return False


@transaction.atomic
def add_prerequisite(source_topic: Topic, target_topic: Topic, rationale: str = "") -> Prerequisite:
    """Adds prerequisite edge source_topic -> target_topic while guaranteeing acyclicity."""
    if source_topic.id == target_topic.id:
        raise ValidationError("A topic cannot be a prerequisite of itself.")
    # Lock existing prerequisite rows to prevent concurrent cycle introduction
    list(Prerequisite.objects.select_for_update().values_list("id", flat=True))
    # Adding source -> target creates a cycle iff target already reaches source
    if has_path(target_topic.id, source_topic.id):
        raise ValidationError(
            f"Adding prerequisite {source_topic.code} -> {target_topic.code} would create a cycle."
        )
    prereq, _ = Prerequisite.objects.get_or_create(
        source_topic=source_topic,
        target_topic=target_topic,
        defaults={"rationale": rationale},
    )
    return prereq


@transaction.atomic
def create_new_lesson_version(
    lesson: Lesson,
    *,
    author=None,
    title: str | None = None,
    summary: str | None = None,
    language_policy: str | None = None,
    clone_from: LessonVersion | None = None,
) -> LessonVersion:
    latest = lesson.versions.order_by("-version_number").first()
    next_num = (latest.version_number + 1) if latest else 1
    source = clone_from or latest

    version = LessonVersion.objects.create(
        lesson=lesson,
        version_number=next_num,
        title=title or (source.title if source else lesson.topic.title),
        summary=summary if summary is not None else (source.summary if source else ""),
        language_policy=language_policy
        or (source.language_policy if source else LessonVersion.LanguagePolicy.BILINGUAL),
        status=ContentStatus.DRAFT,
        author=author,
        references=list(source.references) if source else [],
        editorial_notes=source.editorial_notes if source else "",
    )

    if source:
        for blk in source.blocks.all():
            LessonBlock.objects.create(
                lesson_version=version,
                block_type=blk.block_type,
                sequence=blk.sequence,
                content=blk.content,
                resource=blk.resource,
            )
        for lo in source.lesson_objectives.all():
            LessonObjective.objects.create(
                lesson_version=version,
                objective=lo.objective,
            )
    return version
