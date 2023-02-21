import unittest
from ledger import Ledger, Stacks
import reconcile as r


class Review(unittest.TestCase):
    def setUp(self):
        self.state = Ledger(Stacks((("a","b"),("c",)),2)).pick("one","b",0,1)

    def test_ownership(self):
        self.assertEqual(r.locations(self.state), {"a":0,"b":"held","c":1})
        self.assertEqual(r.locations(self.state.release("one"))["b"],1)

    def test_reconcile(self):
        with self.assertRaises(ValueError):
            r.reconcile(self.state,"one",(("a",),("b","c")))
        self.assertEqual(self.state.held.label,"b")
        result = r.reconcile(self.state,"one",(("a",),("c","b")))
        self.assertIn("one",result.finished)
        with self.assertRaises(ValueError):
            r.reconcile(result,"one",result.stacks.bins)
