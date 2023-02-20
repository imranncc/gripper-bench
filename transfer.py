"""A move returns a fresh state. Each stack runs from bottom to top."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Stacks:
    bins: tuple[tuple[str, ...], ...]
    limit: int

    def __post_init__(self):
        if type(self.limit) is not int or self.limit < 1:
            raise ValueError("capacity must be a positive integer")
        if (type(self.bins) is not tuple or len(self.bins) < 2 or
                any(type(b) is not tuple or len(b) > self.limit for b in self.bins)):
            raise ValueError("use two or more tuples within capacity")
        labels = [item for b in self.bins for item in b]
        if any(type(x) is not str or not x.strip() for x in labels) or len(set(labels)) != len(labels):
            raise ValueError("each block needs a unique nonblank label")

    def move(self, source, target):
        if any(type(i) is not int or not 0 <= i < len(self.bins) for i in (source, target)):
            raise ValueError("unknown station")
        if source == target:
            raise ValueError("choose different stations")
        if not self.bins[source]:
            raise ValueError("empty source")
        if len(self.bins[target]) == self.limit:
            raise ValueError("full target")
        updated = list(self.bins)
        updated[target] += updated[source][-1:]
        updated[source] = updated[source][:-1]
        return Stacks(tuple(updated), self.limit)
