import unittest
from feedback import Reading, stroke


def close(*rows):
    return stroke(0, 30, [Reading(*r) for r in rows])


class Signals(unittest.TestCase):
    def test_settle(self):
        v = close((0,0,0), (25,29.5,399), (50,30.5,399))
        self.assertEqual((v.reason, v.events, v.ms), ("settled", ("close","off"), 50))

    def test_final_trip_wins(self):
        v = close((0,0,0), (20,30,10), (40,30,400))
        self.assertEqual((v.reason, v.events[-1]), ("current","off"))

    def test_timeout_at_deadline(self):
        rows = [(i*20, 5*i, 60) for i in range(5)] + [(100,30,60), (120,30,60)]
        self.assertEqual(close(*rows).reason, "timeout")
        self.assertTrue(close(*rows[:-1], (119,30,60)).reached)

    def test_missing_or_duplicate_time(self):
        for ms in (0,26):
            self.assertEqual(close((0,0,0),(ms,10,20)).reason, "clock")

    def test_jitter_breaks_confirmation(self):
        self.assertEqual(close((0,0,1),(20,29.6,1),(40,29.4,1),(60,30,1)).reason, "incomplete")

    def test_drift_against_direction(self):
        self.assertEqual(close((0,0,1),(10,8,1),(20,7.6,1),(30,7.2,1)).reason, "reversal")
        self.assertEqual(close((0,0,1),(10,31,1)).reason, "overshoot")

    def test_no_valid_start(self):
        for rows in [[], [(0,0,400)], [(0,3,0)], [(0,float("nan"),0)], [(0,0,True)]]:
            v = close(*rows)
            self.assertEqual(v.events, ("off",))
            self.assertFalse(v.reached)

    def test_open(self):
        rows = [Reading(0,30,0), Reading(20,0,10), Reading(40,0,10)]
        self.assertEqual(stroke(30,0,rows).events, ("open","off"))
        with self.assertRaises(ValueError):
            stroke(0,0,rows)
