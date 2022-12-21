import unittest
from math import cos, radians, sin

from motion import Jaws, Plate


class Sweep(unittest.TestCase):
    def test_stops_and_contact(self):
        j = Jaws()
        self.assertEqual(j.tips(0), ((17,42),(83,42)))
        self.assertEqual((j.gap(0), j.gap(90)), (60, 0))
        self.assertAlmostEqual(j.contact(30), 30)
        for angle in range(91):
            self.assertAlmostEqual(j.contact(j.gap(angle)), angle, places=6)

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
