from dataclasses import dataclass
from datetime import datetime, timedelta

SCHEDULER_VERSION = "1.0.0"
MIN_EASE = 1.3
MAX_EASE = 3.0


@dataclass(frozen=True)
class ScheduleResult:
    interval_days: float
    ease_factor: float
    lapse_count: int
    due_at: datetime
    status: str
    outcome: str
    scheduler_version: str = SCHEDULER_VERSION


def compute_next_schedule(
    *,
    current_interval: float,
    current_ease: float,
    current_lapses: int,
    response: str,
    now: datetime,
) -> ScheduleResult:
    """
    Deterministic, explainable spaced-repetition interval scheduler.
    - Missed review days do NOT penalize ease or interval; overdue items are simply queued.
    - Valid responses: 'again', 'hard', 'good', 'easy'.
    """
    resp = response.strip().lower()
    if resp not in {"again", "hard", "good", "easy"}:
        raise ValueError(f"Unsupported review response: {response}")

    ease = max(MIN_EASE, min(MAX_EASE, float(current_ease or 2.5)))
    interval = max(0.0, float(current_interval or 0.0))
    lapses = int(current_lapses or 0)

    if resp == "again":
        new_ease = round(max(MIN_EASE, ease - 0.2), 2)
        new_interval = 0.5 if interval > 0 else 1.0
        new_lapses = lapses + 1
        status = "relearning"
        outcome = "incorrect"
    elif resp == "hard":
        new_ease = round(max(MIN_EASE, ease - 0.15), 2)
        new_interval = 1.0 if interval < 1.0 else round(max(1.0, interval * 1.2), 2)
        new_lapses = lapses
        status = "active"
        outcome = "hard"
    elif resp == "good":
        new_ease = round(ease, 2)
        if interval <= 0.0:
            new_interval = 1.0
        elif interval < 2.0:
            new_interval = 3.0
        else:
            new_interval = round(interval * new_ease, 2)
        new_lapses = lapses
        status = "active"
        outcome = "correct"
    else:  # easy
        new_ease = round(min(MAX_EASE, ease + 0.15), 2)
        if interval <= 0.0:
            new_interval = 4.0
        elif interval < 2.0:
            new_interval = 6.0
        else:
            new_interval = round(interval * new_ease * 1.3, 2)
        new_lapses = lapses
        status = "active"
        outcome = "easy"

    # Cap at 365 days for practical long-term retention
    new_interval = min(365.0, new_interval)
    due_at = now + timedelta(days=new_interval)
    return ScheduleResult(
        interval_days=new_interval,
        ease_factor=new_ease,
        lapse_count=new_lapses,
        due_at=due_at,
        status=status,
        outcome=outcome,
    )
