import unittest
from drive import Drive
from motion import Jaws
from timing import motor_rpm, travel_ms


class Timing(unittest.TestCase):
    def test_calibration(self):
        self.assertEqual(motor_rpm(Drive(),Jaws().plate,5,2),600)
        self.assertEqual(travel_ms(Drive(),Jaws(),30,500),40)

    def test_output_to_motor(self):
        self.assertEqual(motor_rpm(Drive(),Jaws().plate,25,12),500)
        with self.assertRaises(ValueError):
            motor_rpm(Drive(),Jaws().plate,25,0)
