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


def tip_path(jaws, step):
    if type(step) is not int or step < 1 or 90 % step:
        raise ValueError("step must divide 90 degrees")
    return [(a, jaws.tips(a)) for a in range(0,91,step)]


def duration_band(drive, jaws, width, observations):
    """Observed extrema only. Never infer a distribution from sparse counts."""
    times = [travel_ms(drive,jaws,width,motor_rpm(drive,jaws.plate,*sample))
             for sample in observations]
    if not times:
        raise ValueError("missing calibration")
    return min(times), max(times)


def deadline_status(band, deadline):
    low, high = band
    if positive(low) > positive(high):
        raise ValueError("reversed interval")
    limit = positive(deadline)
    if low >= limit:
        return "late"
    return "mixed" if high >= limit else "within"
