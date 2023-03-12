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
