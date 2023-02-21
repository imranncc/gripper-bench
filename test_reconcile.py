import unittest
from ledger import Ledger, Stacks
import reconcile as r


class Review(unittest.TestCase):
    def setUp(self):
        self.state = Ledger(Stacks((("a","b"),("c",)),2)).pick("one","b",0,1)

    def test_ownership(self):
        self.assertEqual(r.locations(self.state), {"a":0,"b":"held","c":1})
        self.assertEqual(r.locations(self.state.release("one"))["b"],1)
