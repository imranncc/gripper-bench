import unittest
from pathlib import Path
from drawing import inspect_dxf


class Exchange(unittest.TestCase):
    def test_wrong_unit_or_open_outline(self):
        source = Path("cad/plate.dxf").read_text()
        self.assertEqual(inspect_dxf(source), (4,4))
        for bad in [source.replace("70\n4\n","70\n1\n"),
                    source.replace("11\n100\n","11\n99\n",1),
                    source.replace("40\n3.0","40\n2.0"),
                    source.replace("MOUNT","PIVOT"), source[:-5]]:
            with self.assertRaises(ValueError):
                inspect_dxf(bad)
