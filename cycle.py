"""Evaluate one synthetic pick and release. Nothing is dispatched."""
import json
from dataclasses import dataclass
from pathlib import Path

from feedback import Reading, stroke, DEADLINE_MS
from ledger import Ledger, Stacks
from motion import Jaws
from drive import Drive
from timing import motor_rpm, travel_ms


def decode(case):
    if type(case) is not dict or set(case) != {"post_mm", "width_mm", "close", "open", "calibration"}:
        raise ValueError("expected a complete cycle")
    if type(case["post_mm"]) is not list or len(case["post_mm"]) != 3:
        raise ValueError("expected a circular post")
    traces = {}
    for key in ("close", "open"):
        rows = case[key]
        if type(rows) is not list or any(type(r) is not list or len(r) != 3 for r in rows):
            raise ValueError("each trace must contain triples")
        traces[key] = [Reading(*r) for r in rows]

    sample = case["calibration"]
    if type(sample) is not list or len(sample) != 2:
        raise ValueError("expected output turns and elapsed seconds")
    return traces


def preflight(case, drive=Drive()):
    traces = decode(case)
    jaws = Jaws()
    width = case["width_mm"]
    target = round(jaws.contact(width), 9)
    if width <= 0 or target <= 1:
        raise ValueError("block needs a positive width and resolvable travel")
    # Reject the case if nominal travel leaves no time for confirmation.
    # Elapsed time alone can never establish a completed pick.
    rpm = motor_rpm(drive, jaws.plate, *case["calibration"])
    if travel_ms(drive, jaws, width, rpm) >= DEADLINE_MS:
        return traces, target, "timing"
    if jaws.clearance(case["post_mm"], min(90, target + 0.5)) <= 0:
        return traces, target, "blocked"
    return traces, target, "ready"


@dataclass(frozen=True)
class Result:
    status: str
    state: Ledger
    events: tuple[str, ...]


def replay(state, request, label, source, destination, case, drive=Drive()):
    traces, target, status = preflight(case, drive)
    if status != "ready":
        return Result(status, state, ("off",))
    pending = state.pick(request, label, source, destination)
    close = stroke(0, target, traces["close"])
    if not close.reached:
        return Result("close/" + close.reason, state, close.events)
    opened = stroke(target, 0, traces["open"])
    events = close.events + opened.events
    if not opened.reached:
        return Result("hold/" + opened.reason, pending, events)
    return Result("placed", pending.release(request), events)
