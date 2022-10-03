import unittest
from fractions import Fraction as F
from gears import Train


class Pitch(unittest.TestCase):

    def test_reject_invalid(self):
        for teeth,m in [((1,),1), ((12,True),1), ((0,2),1), ((3,5),0.5), ((1,2),-1)]:
            with self.assertRaises(ValueError):
                Train(teeth,m)


    def test_pitch_units(self):
        self.assertEqual(Train((20,21,40), F(1,2)).diameters, (10,F(21,2),20))
