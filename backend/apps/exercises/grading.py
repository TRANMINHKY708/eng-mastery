import re
import unicodedata
from dataclasses import dataclass
from typing import Any

from apps.exercises.models import ExerciseType, OBJECTIVE_EXERCISE_TYPES, Question

GRADER_VERSION = "1.0.0"


@dataclass
class GradeResult:
    awarded_points: float | None
    max_points: float
    is_correct: bool | None
    feedback: dict[str, Any]


def normalize_text(
    text: str,
    *,
    case_sensitive: bool = False,
    ignore_punctuation: bool = True,
) -> str:
    s = unicodedata.normalize("NFKC", str(text or "")).strip()
    if ignore_punctuation:
        s = re.sub(r"[^\w\s']", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    if not case_sensitive:
        s = s.lower()
    return s


def validate_question_schema(question_type: str, payload: dict[str, Any], answer_key: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    if question_type in {
        ExerciseType.SINGLE_CHOICE,
        ExerciseType.LISTENING_COMPREHENSION,
        ExerciseType.READING_COMPREHENSION,
    }:
        if not isinstance(payload.get("options"), list) or len(payload["options"]) < 2:
            errors.append("Choice questions require at least 2 options in payload.options.")
        if "correct_option" not in answer_key:
            errors.append("Choice questions require answer_key.correct_option.")
    elif question_type == ExerciseType.MULTI_SELECT:
        if not isinstance(payload.get("options"), list) or len(payload["options"]) < 2:
            errors.append("Multi-select requires payload.options.")
        if not isinstance(answer_key.get("correct_options"), list) or not answer_key["correct_options"]:
            errors.append("Multi-select requires answer_key.correct_options list.")
    elif question_type == ExerciseType.TRUE_FALSE:
        if not isinstance(answer_key.get("correct"), bool):
            errors.append("True/False requires boolean answer_key.correct.")
    elif question_type in {
        ExerciseType.FILL_BLANK,
        ExerciseType.SHORT_ANSWER,
        ExerciseType.ERROR_CORRECTION,
        ExerciseType.DICTATION,
    }:
        if not answer_key.get("accepted_answers") and not answer_key.get("blanks"):
            errors.append(f"{question_type} requires answer_key.accepted_answers or answer_key.blanks.")
    elif question_type == ExerciseType.MATCHING:
        if not isinstance(answer_key.get("pairs"), dict) or not answer_key["pairs"]:
            errors.append("Matching requires answer_key.pairs dict.")
    elif question_type == ExerciseType.ORDERING:
        if not isinstance(answer_key.get("order"), list) or len(answer_key["order"]) < 2:
            errors.append("Ordering requires answer_key.order list.")
    elif question_type == ExerciseType.CATEGORIZATION:
        if not isinstance(answer_key.get("categories"), dict) or not answer_key["categories"]:
            errors.append("Categorization requires answer_key.categories dict.")
    return errors


def grade_question(
    question: Question,
    response_payload: dict[str, Any],
    scoring_config: dict[str, Any] | None = None,
) -> GradeResult:
    """Deterministic server-side grader. Returns feedback + explanation AFTER submission."""
    cfg = scoring_config or {}
    qtype = question.question_type
    key = question.answer_key or {}
    max_pts = float(question.points)
    allow_partial = bool(cfg.get("partial_credit", False))
    case_sensitive = bool(cfg.get("case_sensitive", False))
    ignore_punct = bool(cfg.get("ignore_punctuation", True))

    if qtype not in OBJECTIVE_EXERCISE_TYPES:
        return GradeResult(
            awarded_points=None,
            max_points=max_pts,
            is_correct=None,
            feedback={
                "status": "requires_rubric_review",
                "explanation": question.explanation,
                "note": "Productive response recorded for rubric-based self/human review.",
            },
        )

    if qtype in {
        ExerciseType.SINGLE_CHOICE,
        ExerciseType.LISTENING_COMPREHENSION,
        ExerciseType.READING_COMPREHENSION,
    }:
        expected = str(key.get("correct_option", ""))
        submitted = str(response_payload.get("selected", ""))
        ok = submitted == expected
        return GradeResult(
            awarded_points=max_pts if ok else 0.0,
            max_points=max_pts,
            is_correct=ok,
            feedback={
                "correct_answer": expected,
                "explanation": question.explanation,
            },
        )

    if qtype == ExerciseType.TRUE_FALSE:
        expected = bool(key.get("correct"))
        submitted = response_payload.get("value")
        ok = isinstance(submitted, bool) and submitted is expected
        return GradeResult(
            awarded_points=max_pts if ok else 0.0,
            max_points=max_pts,
            is_correct=ok,
            feedback={
                "correct_answer": expected,
                "explanation": question.explanation,
            },
        )

    if qtype == ExerciseType.MULTI_SELECT:
        expected_set = {str(x) for x in key.get("correct_options", [])}
        submitted_list = response_payload.get("selected", [])
        submitted_set = {str(x) for x in submitted_list} if isinstance(submitted_list, list) else set()
        if submitted_set == expected_set:
            awarded, ok = max_pts, True
        elif allow_partial and expected_set:
            tp = len(submitted_set & expected_set)
            fp = len(submitted_set - expected_set)
            ratio = max(0.0, (tp - fp) / len(expected_set))
            awarded, ok = round(max_pts * ratio, 2), False
        else:
            awarded, ok = 0.0, False
        return GradeResult(
            awarded_points=awarded,
            max_points=max_pts,
            is_correct=ok,
            feedback={
                "correct_answer": sorted(expected_set),
                "explanation": question.explanation,
            },
        )

    if qtype in {
        ExerciseType.FILL_BLANK,
        ExerciseType.SHORT_ANSWER,
        ExerciseType.ERROR_CORRECTION,
        ExerciseType.DICTATION,
    }:
        if "blanks" in key and isinstance(key["blanks"], list):
            expected_blanks: list[list[str]] = key["blanks"]
            submitted_blanks = response_payload.get("blanks", [])
            if not isinstance(submitted_blanks, list):
                submitted_blanks = []
            matches = 0
            for idx, accepted_list in enumerate(expected_blanks):
                sub_val = submitted_blanks[idx] if idx < len(submitted_blanks) else ""
                norm_sub = normalize_text(sub_val, case_sensitive=case_sensitive, ignore_punctuation=ignore_punct)
                norm_acc = {
                    normalize_text(a, case_sensitive=case_sensitive, ignore_punctuation=ignore_punct)
                    for a in accepted_list
                }
                if norm_sub in norm_acc:
                    matches += 1
            all_ok = matches == len(expected_blanks) and len(expected_blanks) > 0
            if all_ok:
                awarded = max_pts
            elif allow_partial and expected_blanks:
                awarded = round(max_pts * (matches / len(expected_blanks)), 2)
            else:
                awarded = 0.0
            return GradeResult(
                awarded_points=awarded,
                max_points=max_pts,
                is_correct=all_ok,
                feedback={
                    "correct_answer": [b[0] if b else "" for b in expected_blanks],
                    "explanation": question.explanation,
                },
            )

        accepted = key.get("accepted_answers", [])
        submitted_text = response_payload.get("text", "")
        norm_sub = normalize_text(submitted_text, case_sensitive=case_sensitive, ignore_punctuation=ignore_punct)
        norm_acc = {
            normalize_text(a, case_sensitive=case_sensitive, ignore_punctuation=ignore_punct)
            for a in accepted
        }
        ok = norm_sub in norm_acc
        return GradeResult(
            awarded_points=max_pts if ok else 0.0,
            max_points=max_pts,
            is_correct=ok,
            feedback={
                "correct_answer": accepted[0] if accepted else "",
                "accepted_answers": accepted,
                "explanation": question.explanation,
            },
        )

    if qtype == ExerciseType.MATCHING:
        expected_pairs: dict[str, str] = {str(k): str(v) for k, v in key.get("pairs", {}).items()}
        submitted_pairs = response_payload.get("pairs", {})
        if not isinstance(submitted_pairs, dict):
            submitted_pairs = {}
        correct_count = sum(1 for k, v in expected_pairs.items() if str(submitted_pairs.get(k, "")) == v)
        all_ok = correct_count == len(expected_pairs) and len(expected_pairs) > 0
        awarded = (
            max_pts
            if all_ok
            else (round(max_pts * (correct_count / len(expected_pairs)), 2) if (allow_partial and expected_pairs) else 0.0)
        )
        return GradeResult(
            awarded_points=awarded,
            max_points=max_pts,
            is_correct=all_ok,
            feedback={"correct_answer": expected_pairs, "explanation": question.explanation},
        )

    if qtype == ExerciseType.ORDERING:
        expected_order = [str(x) for x in key.get("order", [])]
        submitted_order = response_payload.get("order", [])
        if not isinstance(submitted_order, list):
            submitted_order = []
        submitted_strs = [str(x) for x in submitted_order]
        all_ok = submitted_strs == expected_order
        if all_ok:
            awarded = max_pts
        elif allow_partial and expected_order:
            pos_matches = sum(
                1 for idx, item in enumerate(expected_order) if idx < len(submitted_strs) and submitted_strs[idx] == item
            )
            awarded = round(max_pts * (pos_matches / len(expected_order)), 2)
        else:
            awarded = 0.0
        return GradeResult(
            awarded_points=awarded,
            max_points=max_pts,
            is_correct=all_ok,
            feedback={"correct_answer": expected_order, "explanation": question.explanation},
        )

    if qtype == ExerciseType.CATEGORIZATION:
        expected_cats: dict[str, set[str]] = {
            str(cat): {str(i) for i in items} for cat, items in key.get("categories", {}).items()
        }
        submitted_cats = response_payload.get("categories", {})
        if not isinstance(submitted_cats, dict):
            submitted_cats = {}
        total_items = sum(len(v) for v in expected_cats.values())
        correct_items = 0
        for cat, exp_set in expected_cats.items():
            sub_set = {str(i) for i in submitted_cats.get(cat, [])} if isinstance(submitted_cats.get(cat), list) else set()
            correct_items += len(exp_set & sub_set)
        all_ok = total_items > 0 and correct_items == total_items and sum(
            len(v) for v in submitted_cats.values() if isinstance(v, list)
        ) == total_items
        awarded = (
            max_pts
            if all_ok
            else (round(max_pts * (correct_items / total_items), 2) if (allow_partial and total_items) else 0.0)
        )
        return GradeResult(
            awarded_points=awarded,
            max_points=max_pts,
            is_correct=all_ok,
            feedback={
                "correct_answer": {k: sorted(v) for k, v in expected_cats.items()},
                "explanation": question.explanation,
            },
        )

    return GradeResult(
        awarded_points=0.0,
        max_points=max_pts,
        is_correct=False,
        feedback={"explanation": question.explanation},
    )
