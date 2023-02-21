import unittest
from ledger import Ledger, Stacks


class Custody(unittest.TestCase):
    def setUp(self):
        self.before = Ledger(Stacks((("red","blue"), ("lime",), ()), 2))
        self.mid = self.before.pick("a","blue",0,1)

    def test_conservation(self):
        end = self.mid.release("a")
        self.assertEqual(self.mid.stacks.bins, (("red",),("lime",),()))
        self.assertEqual(end.stacks, self.before.stacks.move(0,1))
        for point in (self.before,self.mid,end):
            labels = sum(point.stacks.bins, ()) + ((point.held.label,) if point.held else ())
            self.assertCountEqual(labels, ["red","blue","lime"])

    def test_wrong_release_and_second_pick(self):
        with self.assertRaises(ValueError):
            self.mid.release("b")
        with self.assertRaises(ValueError):
            self.mid.pick("b","red",0,2)
        self.assertEqual(self.mid.held.label, "blue")

    def test_duplicate_and_full(self):
        end = self.mid.release("a")
        with self.assertRaisesRegex(ValueError, "completed"):
            end.pick("a","red",0,2)
        with self.assertRaisesRegex(ValueError, "full"):
            end.pick("b","red",0,1)
        with self.assertRaises(ValueError):
            end.release("a")

    def test_wrong_top_and_invalid_stations(self):
        for args in [("red",0,1),("blue",-1,1),("blue",0,0),("blue",0,3),("blue",2,0)]:
            with self.assertRaises(ValueError):
                self.before.pick("a",*args)

    def test_inventory_contract(self):
        for bins in [(("r",),("r",)), (("r","s"),()), (("",),()), ([],())]:
            with self.assertRaises(ValueError):
                Stacks(bins,1)
