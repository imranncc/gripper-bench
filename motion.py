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
