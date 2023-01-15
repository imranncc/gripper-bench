import unittest
from drive import Drive
from motion import Jaws
from timing import motor_rpm, travel_ms, tip_path


class Timing(unittest.TestCase):
    def test_calibration(self):
        self.assertEqual(motor_rpm(Drive(),Jaws().plate,5,2),600)
        self.assertEqual(travel_ms(Drive(),Jaws(),30,500),40)

    def test_endpoints(self):
        j = Jaws()
        path = tip_path(j,10)
        self.assertEqual(len(path),10)
        for angle,(left,right) in path:
            self.assertAlmostEqual(left[0]+right[0],100)
            self.assertAlmostEqual(right[0]-left[0]-6,j.gap(angle))
        self.assertAlmostEqual(path[-1][1][0][1],12)
        self.assertEqual(travel_ms(Drive(),j,0,600),100)

    def test_units_and_invalid(self):
        for x in (0,False,-1,0.1):
            with self.assertRaises(ValueError):
                motor_rpm(Drive(),Jaws().plate,1,x)
        with self.assertRaises(ValueError):
            tip_path(Jaws(),7)

    def test_output_to_motor(self):
        self.assertEqual(motor_rpm(Drive(),Jaws().plate,25,12),500)
        with self.assertRaises(ValueError):
            motor_rpm(Drive(),Jaws().plate,25,0)

    def test_observed_range(self):
        from timing import duration_band
        self.assertEqual(duration_band(Drive(),Jaws(),30,[(25,36),(25,12),(25,18)]), (40,120))
        with self.assertRaises(ValueError):
            duration_band(Drive(),Jaws(),30,[])

    def test_interval_deadline(self):
        from timing import deadline_status
        self.assertEqual(deadline_status((40,119),120), "within")
        self.assertEqual(deadline_status((40,120),120), "mixed")
        self.assertEqual(deadline_status((120,130),120), "late")
