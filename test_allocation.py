import unittest
from fractions import Fraction as F
from allocation import allocate
from drive import Drive, Plate, Train


class SharedStock(unittest.TestCase):
    def test_exclusive_use_across_planes(self):
        drive = Drive(right=Train((32,18,64),F(1,2)))
        self.assertEqual(list(allocate(drive,Plate(),(18,18))),[])
        self.assertEqual(list(allocate(drive,Plate(),(18,18,18))),[drive])

    def test_existing_contract(self):
        drive = Drive()
        options = list(allocate(drive,Plate(),(18,18,36,17,19)))
        self.assertEqual(len(options),3)
        for option in options:
            self.assertEqual(option.check(Plate()),(F(1,4),F(-1,4)))
        with self.assertRaises(ValueError):
            list(allocate(drive,Plate(spacing=67),(18,18,36)))

    def test_incompatible_modules(self):
        drive = Drive(right=Train((10,18,20),1))
        with self.assertRaisesRegex(ValueError,"shared module"):
            list(allocate(drive,Plate(),(18,18,18)))
