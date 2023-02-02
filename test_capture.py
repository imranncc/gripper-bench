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
