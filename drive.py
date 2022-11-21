"""A common reduction feeding two output trains in separate planes."""
from dataclasses import dataclass
from fractions import Fraction

from gears import Train, positive, cascade
from plate import Plate


@dataclass(frozen=True)
class Drive:
    common: Train = Train((18, 36), Fraction(1, 2))
    left: Train = Train((20, 18, 18, 40), Fraction(1, 2))
    right: Train = Train((20, 36, 40), Fraction(1, 2))

    def margins(self, plate):
        # One branch runs each way from the midpoint of the pivots.
        required = Fraction(str(plate.spacing)) / 2
        return (self.left.span - required, self.right.span - required)

    def gains(self):
        return (cascade(self.common, self.left),
                cascade(self.common, self.right))

    def check(self, plate, target=4, input_span=Fraction(27, 2)):
        if self.common.span != positive(input_span):
            raise ValueError("input span")
        if any(self.margins(plate)):
            raise ValueError("pivot spacing")
        expected = 1 / positive(target)
        if self.gains() != (expected, -expected):
            raise ValueError("incorrect reduction or direction")
        return self.gains()

    def alternatives(self, plate, candidates):
        """Screen proposed right branches without changing this drive."""
        from dataclasses import replace
        report = []
        for candidate in candidates:
            if not isinstance(candidate, Train):
                raise ValueError("expected right-hand trains")
            option = replace(self, right=candidate)
            try:
                option.check(plate)
            except ValueError as error:
                report.append(str(error))
            else:
                report.append("fits")
        return tuple(report)
