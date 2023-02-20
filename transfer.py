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
