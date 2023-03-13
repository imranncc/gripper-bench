import json
import unittest
from math import cos, radians, sin
from pathlib import Path

from cycle import Ledger, Stacks, replay


class Cycle(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(Path("examples/cycle.json").read_text())
        self.start = Ledger(Stacks((("blue","lime"),(),()), 2))

    def run_case(self):
        return replay(self.start, "one", "lime", 0, 1, self.data)

    def test_complete_and_duplicate(self):
        r = self.run_case()
        self.assertEqual(r.events, ("close","off","open","off"))
        self.assertEqual(r.state.stacks.bins, (("blue",),("lime",),()))
        with self.assertRaisesRegex(ValueError, "completed"):
            replay(r.state,"one","blue",0,2,self.data)

    def test_hold_when_open_fails(self):
        self.data["open"][-1][-1] = 400
        r = self.run_case()
        self.assertEqual((r.status,r.state.held.label), ("hold/current","lime"))
        self.assertEqual(r.state.stacks.bins, (("blue",),(),()))
        with self.assertRaisesRegex(ValueError, "reconcile"):
            replay(r.state,"two","blue",0,2,self.data)

    def test_close_fault_preserves_source(self):
        self.data["close"].pop()
        r = self.run_case()
        self.assertEqual((r.status,r.state), ("close/incomplete",self.start))
        self.assertEqual(r.events, ("close","off"))

    def test_sweep_includes_endpoint_band(self):
        # Centre 4.1 mm beyond the nominal ray, inside the allowed overtravel.
        a = radians(30)
        self.data["post_mm"] = [17+25*sin(a)+4.1*cos(a), 12+25*cos(a)-4.1*sin(a), 1]
        r = self.run_case()
        self.assertEqual((r.status,r.events,r.state), ("blocked",("off",),self.start))

    def test_geometry_drives_target(self):
        self.data["width_mm"] = 40
        self.assertEqual(self.run_case().status,"close/overshoot")

    def test_schema(self):
        for key, value in [("extra",1),("post_mm",[1]),("open",[[]]),("width_mm",0)]:
            with self.assertRaises(ValueError):
                replay(self.start,"one","lime",0,1,dict(self.data, **{key:value}))

    def test_exact_upper_angle_boundary(self):
        self.data["close"][-1][1] = 30.5
        self.assertEqual(self.run_case().status, "placed")

    def test_four_moves_and_interruption(self):
        for fault in [False, True]:
            state = Ledger(Stacks((("blue","lime"),("rust","sand"),()),4))
            for i, label in enumerate(("lime","sand","blue","rust")):
                if fault and i == 2:
                    self.data["open"][-1][-1] = 400
                result = replay(state,str(i),label,i % 2,2,self.data)
                state = result.state
                if result.status != "placed":
                    break
            if fault:
                self.assertEqual(state.stacks.bins, ((),("rust",),("lime","sand")))
                self.assertEqual(state.held.label, "blue")
            else:
                self.assertEqual(state.stacks.bins, ((),(),("lime","sand","blue","rust")))

    def test_nominal_deadline(self):
        self.data["calibration"] = [25,36]
        r = self.run_case()
        self.assertEqual((r.status,r.events,r.state), ("timing",("off",),self.start))
        self.data["calibration"] = [25,35]
        self.assertEqual(self.run_case().status, "placed")

    def test_wrong_drive_never_picks(self):
        from drive import Drive
        bad = Drive(left=Drive().right)
        with self.assertRaisesRegex(ValueError, "direction"):
            replay(self.start,"one","lime",0,1,self.data,bad)
        self.assertIsNone(self.start.held)
