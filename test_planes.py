import unittest
import xml.etree.ElementTree as ET

from drive import Drive


class Planes(unittest.TestCase):
    def test_centres_and_radii(self):
        circles = ET.parse("cad/drive.svg").findall(".//{*}circle")
        d = Drive()
        expected = []
        for train, x, y, sign in [(d.common,342,145,1),(d.left,450,288,-1),(d.right,450,465,1)]:
            expected.extend((x+sign*8*c,y,4*diameter)
                            for c,diameter in zip(train.centres,train.diameters))
        self.assertEqual([tuple(float(e.get(k)) for k in ("cx","cy","r")) for e in circles], expected)
