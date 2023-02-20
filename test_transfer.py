import unittest
from transfer import Stacks


class Store(unittest.TestCase):
    def test_unique(self):
        with self.assertRaises(ValueError):
            Stacks((("blue",),("blue",)),1)
        self.assertEqual(Stacks((("red",),()),1).bins[0],("red",))

    def test_no_mutation(self):
        original = Stacks((("red","blue"),()),2)
        moved = original.move(0,1)
        self.assertEqual(moved.bins,(("red",),("blue",)))
        self.assertEqual(original.bins,(("red","blue"),()))
        with self.assertRaises(ValueError):
            original.move(-2,1)
