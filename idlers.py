"""Enumerate exact layouts for one or two external idlers."""
from collections import Counter
from itertools import product

from gears import Train, positive


def layouts(template, stock, span):
    if type(stock) is not tuple or len(stock) > 64 or any(type(z) is not int or z <= 0 for z in stock):
        raise ValueError("expected up to 64 positive integer idler counts")
    positive(span)
    available = Counter(stock)
    sizes = sorted(available)
    for count in (1,2):
        for middle in product(sizes,repeat=count):
            if Counter(middle) - available:
                continue
            teeth = (template.teeth[0], *middle, template.teeth[-1])
            train = Train(teeth,template.module_mm)
            if train.span == span and train.gain == template.gain:
                yield train
