import unittest
from transfer import Stacks


class Store(unittest.TestCase):
    def test_unique(self):
        with self.assertRaises(ValueError):
            Stacks((("blue",),("blue",)),1)
        self.assertEqual(Stacks((("red",),()),1).bins[0],("red",))
