import unittest
import feedback as f


class Capture(unittest.TestCase):
    def test_raw(self):
        self.assertTrue(f.valid(f.Reading(0,30,0)))
        for row in (f.Reading(True,30,0), f.Reading(10,float("nan"),3), f.Reading(1,0,-1)):
            self.assertFalse(f.valid(row))

    def test_clock(self):
        self.assertEqual(f.clock_fault(f.Reading(1,0,0),None,0),"origin")
        self.assertEqual(f.clock_fault(f.Reading(120,30,0),100,0),"timeout")
        self.assertEqual(f.clock_fault(f.Reading(30,0,0),4,0),"clock")
        self.assertIsNone(f.clock_fault(f.Reading(30,0,0),5,0))

    def test_motion_precedence(self):
        self.assertEqual(f.motion_fault(f.Reading(0,32,400),30,20,1),"current")
        self.assertEqual(f.motion_fault(f.Reading(0,32,399),30,20,1),"overshoot")
        self.assertEqual(f.motion_fault(f.Reading(0,21,10),0,20,-1),"reversal")

    def test_trailing_samples(self):
        data = [f.Reading(0,0,0),f.Reading(10,30,400),f.Reading(10,30,0),f.Reading(20,30,0)]
        verdict, extra = f.inspect_capture(0,30,data)
        self.assertEqual((verdict.reason,extra),("current",2))
