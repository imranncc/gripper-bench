import json
import unittest
from pathlib import Path
import cycle


class Case(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(Path("examples/cycle.json").read_text())

    def test_decode(self):
        self.assertEqual(cycle.decode(self.data)["open"][1].angle,12)
        for field in ("close","calibration","post_mm"):
            with self.assertRaises(ValueError):
                cycle.decode(dict(self.data, **{field:[0]}))

    def test_gate(self):
        self.assertEqual(cycle.preflight(self.data)[2],"ready")
        self.assertEqual(cycle.preflight(dict(self.data,post_mm=[17,46,1]))[2],"blocked")
        self.assertEqual(cycle.preflight(dict(self.data,calibration=[25,36]))[2],"timing")

    def test_stop_consumption(self):
        def moves():
            yield "a","lime",0,1,dict(self.data,close=[])
            self.fail("read beyond the first failure")
        start = cycle.Ledger(cycle.Stacks((("lime",),()),1))
        results = cycle.run_batch(start,moves())
        self.assertEqual([r.status for r in results],["close/incomplete"])
