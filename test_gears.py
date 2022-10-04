import unittest
from fractions import Fraction as F
from gears import Train


class Pitch(unittest.TestCase):
    def test_fractional_idler(self):
        t = Train((20,21,40), F(1,2))
        self.assertEqual(t.diameters, (10,F(21,2),20))
        self.assertEqual(t.centres, (0,F(41,4),F(51,2)))
        self.assertEqual(t.span, F(51,2))

    def test_module_scales_only_geometry(self):
        a = Train((13,17,23), F(1,4))
        b = Train(a.teeth, 1)
        self.assertEqual(4*a.span,b.span)
        self.assertEqual(a.gain,b.gain)

    def test_direct_and_idler(self):
        self.assertEqual(Train((17,23),1).gain,F(-17,23))
        self.assertEqual(Train((17,9,23),1).gain,F(17,23))

    def test_reject_invalid(self):
        for teeth,m in [((1,),1), ((12,True),1), ((0,2),1), ((3,5),0.5), ((1,2),-1)]:
            with self.assertRaises(ValueError):
                Train(teeth,m)

    def test_multi_stage_speed(self):
        from gears import cascade
        stages = (Train((13,17),1), Train((17,23),1), Train((23,26),1))
        self.assertEqual(120*cascade(*stages), -60)
        with self.assertRaises(ValueError):
            cascade()

    def test_pitch_units(self):
        self.assertEqual(Train((20,21,40), F(1,2)).diameters, (10,F(21,2),20))

    def test_inverse_idler(self):
        from gears import idler_for
        self.assertEqual(idler_for(20,40,F(1,2),33).teeth, (20,36,40))
        for span in (F(131,4), 15):
            with self.assertRaises(ValueError):
                idler_for(20,40,F(1,2),span)
