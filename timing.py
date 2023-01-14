"""Ideal timing estimates from observed output turns on the same setup."""
from fractions import Fraction

from gears import positive


def motor_rpm(drive, plate, output_turns, elapsed_s):
    gain, _ = drive.check(plate)
    return 60 * positive(output_turns) / (positive(elapsed_s) * gain)


def travel_ms(drive, jaws, width, rpm):
    gain, _ = drive.check(jaws.plate)
    angle = round(jaws.contact(width), 9)
    turns = Fraction(str(angle)) / 360
    return turns * 60000 / (positive(rpm) * gain)
