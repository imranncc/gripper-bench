import unittest
from examples.faults import scenarios


class Matrix(unittest.TestCase):
    def test_fault_locations(self):
        self.assertEqual(list(scenarios()), [
            ("control","placed","target"),
            ("tangent","blocked","source"),
            ("deadline","timing","source"),
            ("truncated","close/incomplete","source"),
            ("trip","hold/current","held")])
