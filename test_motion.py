import unittest
from math import cos, radians, sin

from motion import Jaws, Plate


class Sweep(unittest.TestCase):

    def test_gap(self):
        self.assertEqual(Jaws().gap(90), 0)
        with self.assertRaises(ValueError):
            Jaws(Plate(spacing=65))
