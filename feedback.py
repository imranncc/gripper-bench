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


@dataclass(frozen=True)
class Verdict:
    reason: str
    ms: int
    events: tuple[str, ...]

    @property
    def reached(self):
        return self.reason == "settled"


def stroke(start, target, readings):
    if not all(number(x) and 0 <= x <= 90 for x in (start, target)) or abs(target-start) <= 1:
        raise ValueError("stroke needs distinct angles within travel")
    direction = 1 if target > start else -1
    action = "close" if direction == 1 else "open"
    last = None
    settled = 0
    extreme = start

    def stop(reason, ms):
        return Verdict(reason, ms, (action, "off") if last is not None else ("off",))

    for row in readings:
        fault = clock_fault(row, last, start) or motion_fault(row, target, extreme, direction)
        if fault:
            if fault == "invalid":
                return stop(fault, 0 if last is None else last)
            return stop(fault, row.ms)
        if direction * (row.angle - extreme) > 0:
            extreme = row.angle
        last = row.ms
        settled = settled + 1 if abs(target - row.angle) <= 0.5 else 0
        if settled == 2:
            return stop("settled", row.ms)
    return stop("incomplete", 0 if last is None else last)


def inspect_capture(start, target, rows):
    """Count records after termination, including repeated timestamps."""
    source = iter(rows)
    verdict = stroke(start,target,source)
    return verdict, sum(1 for _ in source)
