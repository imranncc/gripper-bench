"""Two equal capsule links, angles measured inward from vertical."""
from dataclasses import dataclass
from math import asin, atan2, cos, degrees, hypot, radians, sin

from plate import Plate, number


@dataclass(frozen=True)
class Jaws:
    plate: Plate = Plate()
    length: float = 30
    radius: float = 3

    def __post_init__(self):
        if not isinstance(self.plate, Plate) or not all(
                number(x) and x > 0 for x in (self.length, self.radius)):
            raise ValueError("invalid linkage")
        if self.gap(90) < 0:
            raise ValueError("links cross before the end stop")

    def gap(self, angle):
        if not number(angle) or not 0 <= angle <= 90:
            raise ValueError("outside travel")
        return self.plate.spacing - 2 * (self.radius + self.length * sin(radians(angle)))

    def contact(self, width):
        if not number(width) or not self.gap(90) <= width <= self.gap(0):
            raise ValueError("width outside travel")
        return degrees(asin(min(1, (self.gap(0) - width) / (2 * self.length))))

    def tips(self, angle):
        self.gap(angle)
        dx = self.length * sin(radians(angle))
        y = self.plate.height / 2 + self.length * cos(radians(angle))
        return ((self.plate.holes[1][1] + dx, y), (self.plate.holes[2][1] - dx, y))

    def clearance(self, obstacle, stop):
        """Minimum signed distance to a circular post during the entire stroke."""
        self.gap(stop)
        x, y, radius = obstacle
        if not all(map(number, obstacle)) or radius < 0:
            raise ValueError("invalid post")
        best = float("inf")
        for sign, (_, px, py, _) in zip((1, -1), self.plate.holes[1:3]):
            u, v = sign * (x - px), y - py
            # The swept centreline is a filled sector. Compare both rays
            # and the outer arc when the point lies inside the angular range.
            for angle in (0, radians(stop)):
                a, b = sin(angle), cos(angle)
                reach = min(self.length, max(0, u * a + v * b))
                best = min(best, hypot(u - reach * a, v - reach * b))
            if 0 <= atan2(u, v) <= radians(stop):
                best = min(best, max(0, hypot(u, v) - self.length))
        return best - self.radius - radius

    def limiting_post(self, posts, stop, uncertainty=0):
        """Return the first tightest post and its conservative clearance."""
        if not number(uncertainty) or uncertainty < 0:
            raise ValueError("invalid uncertainty")
        margins = [self.clearance(post,stop)-uncertainty for post in posts]
        if not margins:
            raise ValueError("no posts")
        index = min(range(len(margins)), key=margins.__getitem__)
        return index, margins[index]
