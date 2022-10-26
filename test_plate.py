import unittest
from pathlib import Path

from plate import Plate, dxf


class Drawing(unittest.TestCase):
    def test_independent_drawing_readback(self):
        data = Path("cad/plate.dxf").read_text()
        self.assertEqual(dxf(Plate()), data)
        lines = iter(data.splitlines())
        entities = []
        for k, v in zip(lines, lines):
            if k == "0":
                entities.append({})
            entities[-1][k] = v
        self.assertEqual(entities[0]["70"], "4")
        self.assertEqual(entities[-1]["0"], "EOF")
        edges = [tuple(float(e[k]) for k in ("10","20","11","21"))
                 for e in entities if e["0"] == "LINE"]
        self.assertEqual(edges, [(0,0,100,0), (100,0,100,24), (100,24,0,24), (0,24,0,0)])
        circles = [(e["8"], float(e["10"]), float(e["20"]), float(e["40"]))
                   for e in entities if e["0"] == "CIRCLE"]
        self.assertEqual(circles, [("MOUNT",6,12,2), ("PIVOT",17,12,3),
                                   ("PIVOT",83,12,3), ("MOUNT",94,12,2)])

    def test_thin_web(self):
        Plate(spacing=74)
        with self.assertRaisesRegex(ValueError, "hole web"):
            Plate(spacing=74.01)

    def test_edge(self):
        Plate(height=10)
        with self.assertRaisesRegex(ValueError, "edge web"):
            Plate(height=9.9)

    def test_invalid(self):
        for x in (False, 0, -4, float("nan"), float("inf")):
            with self.assertRaises(ValueError):
                Plate(bore=x)

    def test_pattern(self):
        p = Plate(width=110)
        self.assertEqual([h[1] for h in p.holes], [6,22,88,104])

    def test_two_holes_can_drift(self):
        from plate import web_budget
        self.assertEqual(web_budget(Plate(spacing=72),0.25,0.25),2)
        self.assertLess(web_budget(Plate(spacing=72),0.26,0.25),2)
        self.assertEqual(web_budget(Plate(),0,0),4)
        with self.assertRaises(ValueError):
            web_budget(Plate(),-1,0)
