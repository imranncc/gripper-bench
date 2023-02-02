import unittest
import feedback as f


class Capture(unittest.TestCase):
    def test_raw(self):
        self.assertTrue(f.valid(f.Reading(0,30,0)))
        for row in (f.Reading(True,30,0), f.Reading(10,float("nan"),3), f.Reading(1,0,-1)):
            self.assertFalse(f.valid(row))
