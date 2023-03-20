import unittest
from examples.stock import report


class Report(unittest.TestCase):
    def test_repeatable_output(self):
        stock = (17,18,18,19,36)
        self.assertEqual(list(report(stock)),list(report(stock[::-1])))
        self.assertEqual(list(report(stock))[1],"(18, 18) | (36,) | 19/2 / 37/2 mm")
        self.assertEqual(list(report((18,36))),[])
