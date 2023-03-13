"""Compare outcomes while changing just one observation or input per case."""
import json
from pathlib import Path

from cycle import Ledger, Stacks, replay


def scenarios():
    case = json.loads(Path("examples/cycle.json").read_text())
    start = Ledger(Stacks((("lime",),()),1))
    for name, change in (
        ("control", {}),
        ("tangent", {"post_mm":[17,46,1]}),
        ("deadline", {"calibration":[25,36]}),
        ("truncated", {"close":case["close"][:-1]}),
        ("trip", {"open":case["open"][:-1]+[[60,0,400]]})
    ):
        r = replay(start,"pick","lime",0,1,dict(case,**change))
        location = "held" if r.state.held else "source" if r.state.stacks.bins[0] else "target"
        yield name, r.status, location


if __name__ == "__main__":
    for row in scenarios():
        print(" | ".join(row))
