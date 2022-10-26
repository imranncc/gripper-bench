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


def dxf(plate):
    pairs = [(0, "SECTION"), (2, "HEADER"), (9, "$INSUNITS"), (70, 4),
             (0, "ENDSEC"), (0, "SECTION"), (2, "ENTITIES")]
    w, h = plate.width, plate.height
    corners = [(0, 0), (w, 0), (w, h), (0, h), (0, 0)]
    for (x, y), (u, v) in zip(corners, corners[1:]):
        pairs.extend([(0, "LINE"), (8, "OUTLINE"), (10, x), (20, y), (11, u), (21, v)])
    for layer, x, y, radius in plate.holes:
        pairs.extend([(0, "CIRCLE"), (8, layer), (10, x), (20, y), (40, radius)])
    pairs.extend([(0, "ENDSEC"), (0, "EOF")])
    return "".join(f"{key}\n{value}\n" for key, value in pairs)


if __name__ == "__main__":
    print(dxf(Plate()), end="")


def web_budget(plate, centre_error, radius_error):
    """Smallest web with independent radial centre and radius error bounds."""
    if not all(number(x) and x >= 0 for x in (centre_error, radius_error)):
        raise ValueError("nonnegative radial bounds required")
    loss = centre_error + radius_error
    edge = min(min(x, plate.width-x, y, plate.height-y) - r
               for _, x, y, r in plate.holes) - loss
    pair = min(math.dist(a[1:3],b[1:3]) - a[3] - b[3]
               for a,b in combinations(plate.holes,2)) - 2*loss
    return min(edge, pair)
