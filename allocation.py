"""Allocate an idler multiset across both output planes."""
from collections import Counter
from dataclasses import replace
from fractions import Fraction

from idlers import layouts


def allocate(drive, plate, stock):
    drive.check(plate)
    if drive.left.module_mm != drive.right.module_mm:
        raise ValueError("one stock drawer requires a shared module")
    span = Fraction(str(plate.spacing)) / 2
    right_options = tuple(layouts(drive.right,stock,span))
    for left in layouts(drive.left,stock,span):
        remaining = Counter(stock) - Counter(left.teeth[1:-1])
        for right in right_options:
            if Counter(right.teeth[1:-1]) - remaining:
                continue
            proposal = replace(drive,left=left,right=right)
            proposal.check(plate)
            yield proposal
