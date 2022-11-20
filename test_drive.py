import unittest
from fractions import Fraction as F
from drive import Drive, Plate, Train


class Branches(unittest.TestCase):

    def test_offsets(self):
        self.assertEqual(Drive().margins(Plate(spacing=67)), (F(-1,2),F(-1,2)))

    def test_signed_shaft_turns(self):
        self.assertEqual(Drive().gains(), (F(1,4),F(-1,4)))
