import unittest
from fractions import Fraction as F
from drive import Drive, Plate, Train


class Branches(unittest.TestCase):
    def test_both_outputs(self):
        self.assertEqual(Drive().check(Plate()), (F(1,4),F(-1,4)))

    def test_same_span_wrong_direction(self):
        d = Drive(left=Drive().right)
        self.assertEqual(d.margins(Plate()), (0,0))
        with self.assertRaisesRegex(ValueError, "direction"):
            d.check(Plate())

    def test_same_span_wrong_ratio(self):
        d = Drive(right=Train((22,36,38),F(1,2)))
        self.assertEqual(d.margins(Plate()), (0,0))
        with self.assertRaisesRegex(ValueError, "reduction"):
            d.check(Plate())

    def test_wrong_spans(self):
        with self.assertRaisesRegex(ValueError, "input span"):
            Drive().check(Plate(),input_span=13)
        with self.assertRaisesRegex(ValueError, "pivot spacing"):
            Drive().check(Plate(spacing=67))

    def test_no_rounding_between_stages(self):
        d = Drive(common=Train((13,21),1), left=Train((20,18,18,40),F(1,2)))
        self.assertEqual(d.check(Plate(), F(42,13),17), (F(13,42),F(-13,42)))

    def test_offsets(self):
        self.assertEqual(Drive().margins(Plate(spacing=67)), (F(-1,2),F(-1,2)))

    def test_signed_shaft_turns(self):
        self.assertEqual(Drive().gains(), (F(1,4),F(-1,4)))

    def test_candidate_screen(self):
        drive = Drive()
        self.assertEqual(drive.alternatives(Plate(), [drive.left,drive.right,drive.common]),
                         ("incorrect reduction or direction","fits","pivot spacing"))
        self.assertEqual(drive.right.teeth, (20,36,40))
