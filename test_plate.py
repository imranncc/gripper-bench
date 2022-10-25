import unittest
from pathlib import Path

from plate import Plate


class Drawing(unittest.TestCase):

    def test_invalid(self):
        for x in (False, 0, -4, float("nan"), float("inf")):
            with self.assertRaises(ValueError):
                Plate(bore=x)

    def test_pattern(self):
        p = Plate(width=110)
        self.assertEqual([h[1] for h in p.holes], [6,22,88,104])
