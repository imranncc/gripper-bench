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

    def test_endpoints_miss_post(self):
        # At 45 degrees the post lies inside the sector, 15 mm from both rays.
        j = Jaws()
        self.assertAlmostEqual(j.clearance((32, 27, 1), 0), 11)
        self.assertAlmostEqual(j.clearance((32, 27, 1), 90), -4)
        self.assertAlmostEqual(j.clearance((68, 27, 1), 90), -4)

    def test_arc_between_samples(self):
        angle = radians(35)
        post = (17 + 33.99*sin(angle), 12 + 33.99*cos(angle), 1)
        self.assertAlmostEqual(Jaws().clearance(post, 60), -0.01)
        self.assertGreater(Jaws().clearance(post, 30), 0)

    def test_tangent_and_behind(self):
        self.assertAlmostEqual(Jaws().clearance((17, 46, 1), 90), 0)
        self.assertAlmostEqual(Jaws().clearance((17, 2, 1), 90), 6)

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

    def test_limiting_post(self):
        posts = [(17,50,1),(83,47,1),(17,47,1)]
        self.assertEqual(Jaws().limiting_post(posts,90,1.25), (1,-0.25))
        with self.assertRaises(ValueError):
            Jaws().limiting_post([],90)
