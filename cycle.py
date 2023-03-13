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


def run_batch(state, moves):
    """Consume no further requests after the first unresolved result."""
    results = []
    for request, label, source, target, case in moves:
        result = replay(state, request, label, source, target, case)
        results.append(result)
        if result.status != "placed":
            break
        state = result.state
    return tuple(results)


def demo():
    case = json.loads(Path("examples/cycle.json").read_text())
    start = Ledger(Stacks((("blue", "lime"), ("rust", "sand"), ()), 4))
    for fault in (False, True):
        moves = []
        for i, label in enumerate(("lime", "sand", "blue", "rust")):
            data = case
            if fault and i == 2:
                data = dict(case, open=case["open"][:-1] + [[60,0,400]])
            moves.append((str(i), label, i % 2, 2, data))
        result = run_batch(start, moves)[-1]
        state = result.state
        held = state.held.label if state.held else "none"
        print(f"{result.status} | stack {' '.join(state.stacks.bins[2])} | held {held}")


if __name__ == "__main__":
    demo()
