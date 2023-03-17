import unittest
from fractions import Fraction
from gears import Train
from idlers import layouts


class Stock(unittest.TestCase):
    left = Train((20,18,18,40),Fraction(1,2))

    def test_one_copy_is_not_two(self):
        self.assertEqual(list(layouts(self.left,(18,36),33)),[])
        self.assertEqual(list(layouts(self.left,(18,18,18),33)),[self.left])

    def test_distinct_shaft_positions(self):
        options = list(layouts(self.left,(19,17,17),33))
        self.assertEqual([o.teeth[1:-1] for o in options],[(17,19),(19,17)])
        self.assertNotEqual(options[0].centres,options[1].centres)

    def test_fractional_datum(self):
        self.assertEqual(list(layouts(self.left,(18,18),Fraction(65,2))),[])
        with self.assertRaises(ValueError):
            list(layouts(self.left,(True,),33))
