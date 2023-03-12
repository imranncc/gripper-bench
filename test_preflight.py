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
