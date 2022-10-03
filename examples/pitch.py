from fractions import Fraction
from gears import Train

train = Train((20, 21, 40), Fraction(1, 2))
print("Pitch diameters (mm)", *(str(x) for x in train.diameters))
print("Centres (mm)", *(str(x) for x in train.centres))
print("Span (mm)", train.span)
