"""Exact pitch geometry for a collinear train of external gears."""
from dataclasses import dataclass
from fractions import Fraction


def positive(value):
    if type(value) not in (int, Fraction) or value <= 0:
        raise ValueError("use a positive integer or Fraction")
    return Fraction(value)


@dataclass(frozen=True)
class Train:
    teeth: tuple[int, ...]
    module_mm: Fraction

    def __post_init__(self):
        if (type(self.teeth) is not tuple or len(self.teeth) < 2 or
                any(type(z) is not int or z <= 0 for z in self.teeth)):
            raise ValueError("need at least two positive integral tooth counts")
        positive(self.module_mm)

    @property
    def diameters(self):
        return tuple(self.module_mm * z for z in self.teeth)

    @property
    def centres(self):
        points = [Fraction(0)]
        sizes = self.diameters
        for a, b in zip(sizes, sizes[1:]):
            points.append(points[-1] + Fraction(a + b, 2))
        return tuple(points)

    @property
    def span(self):
        return self.centres[-1]

    @property
    def reduction(self):
        return Fraction(self.teeth[-1], self.teeth[0])

    @property
    def gain(self):
        return (-1) ** (len(self.teeth) - 1) / self.reduction


def cascade(*trains):
    """Signed output per input turn for one or more coupled stages."""
    if not trains or not all(isinstance(t, Train) for t in trains):
        raise ValueError("supply at least one train")
    ratio = Fraction(1)
    for train in trains:
        ratio *= train.gain
    return ratio


def idler_for(driver, driven, module, span):
    """Solve the one-idler layout without rounding to a nearby catalogue size."""
    endpoints = Train((driver, driven), module)
    count = (positive(span) - endpoints.span) / module
    if count <= 0 or count.denominator != 1:
        raise ValueError("no exact single idler")
    return Train((driver, int(count), driven), module)
