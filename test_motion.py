import unittest
from math import cos, radians, sin

from motion import Jaws, Plate


class Sweep(unittest.TestCase):

    def test_invalid_travel(self):
        with self.assertRaises(ValueError):
            Jaws(Plate(spacing=65))
        for bad in (-1, 91, float("nan"), True):
            with self.assertRaises(ValueError):
                Jaws().gap(bad)
        with self.assertRaises(ValueError):
            Jaws().contact(61)

    def test_gap(self):
        self.assertEqual(Jaws().gap(90), 0)
        with self.assertRaises(ValueError):
            Jaws(Plate(spacing=65))

    def test_inverse(self):
        self.assertAlmostEqual(Jaws().contact(30),30)
        with self.assertRaises(ValueError):
            Jaws().contact(61)
