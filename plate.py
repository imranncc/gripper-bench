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
        for _, x, y, r in self.holes:
            if min(x, self.width - x, y, self.height - y) - r < 2:
                raise ValueError("edge web below 2 mm")
        for a, b in combinations(self.holes, 2):
            if math.dist(a[1:3], b[1:3]) - a[3] - b[3] < 2:
                raise ValueError("hole web below 2 mm")

    @property
    def holes(self):
        mid = self.height / 2
        x = (self.width - self.spacing) / 2
        return (("MOUNT", 6, mid, 2), ("PIVOT", x, mid, self.bore / 2),
                ("PIVOT", self.width - x, mid, self.bore / 2),
                ("MOUNT", self.width - 6, mid, 2))
