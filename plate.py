"""A drawing in mm, with its origin at the lower left."""
import math
from dataclasses import dataclass
from itertools import combinations


def number(x):
    return type(x) in (int, float) and -10000 <= x <= 10000 and math.isfinite(x)


@dataclass(frozen=True)
class Plate:
    width: float = 100
    height: float = 24
    spacing: float = 66
    bore: float = 6

    def __post_init__(self):
        if not all(number(x) and x > 0 for x in vars(self).values()):
            raise ValueError("invalid plate dimensions")

    @property
    def holes(self):
        mid = self.height / 2
        x = (self.width - self.spacing) / 2
        return (("MOUNT", 6, mid, 2), ("PIVOT", x, mid, self.bore / 2),
                ("PIVOT", self.width - x, mid, self.bore / 2),
                ("MOUNT", self.width - 6, mid, 2))
