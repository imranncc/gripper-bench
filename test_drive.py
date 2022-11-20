import unittest
from fractions import Fraction as F
from drive import Drive, Plate, Train


class Branches(unittest.TestCase):

    def test_offsets(self):
        self.assertEqual(Drive().margins(Plate(spacing=67)), (F(-1,2),F(-1,2)))
