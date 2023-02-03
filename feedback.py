"""Classify a completed synthetic signal trace. Never write to a device."""
from dataclasses import dataclass

from plate import number

DEADLINE_MS = 120


@dataclass(frozen=True)
class Reading:
    ms: int
    angle: float
    current_ma: int


def valid(row):
    return (isinstance(row, Reading) and type(row.ms) is int and row.ms >= 0
            and type(row.current_ma) is int and row.current_ma >= 0
            and number(row.angle) and 0 <= row.angle <= 90)


def clock_fault(row, last, start):
    if not valid(row):
        return "invalid"
    if last is None:
        if row.ms != 0 or abs(row.angle - start) > 0.5:
            return "origin"
    elif not 0 < row.ms - last <= 25:
        return "clock"
    return "timeout" if row.ms >= DEADLINE_MS else None


def motion_fault(row, target, extreme, direction):
    """Classify a validated sample against the furthest accepted position."""
    if row.current_ma >= 400:
        return "current"
    if direction * (row.angle - target) > 0.5:
        return "overshoot"
    if direction * (extreme - row.angle) > 0.5:
        return "reversal"
    return None
