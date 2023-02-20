"""A replay ledger keeps ownership explicit while a block is in transit."""
from dataclasses import dataclass, field

from transfer import Stacks


@dataclass(frozen=True)
class Carry:
    request: str
    label: str
    destination: int


@dataclass(frozen=True)
class Ledger:
    stacks: Stacks
    held: Carry | None = None
    finished: frozenset[str] = field(default_factory=frozenset)

    def pick(self, request, label, source, destination):
        if self.held is not None:
            raise ValueError("reconcile held block first")
        if type(request) is not str or not request.strip() or request in self.finished:
            raise ValueError("invalid or completed request")
        # Check the complete route before removing an item.
        proposed = self.stacks.move(source, destination)
        if proposed.bins[destination][-1] != label:
            raise ValueError("unexpected block on top")
        bins = list(self.stacks.bins)
        bins[source] = proposed.bins[source]
        return Ledger(Stacks(tuple(bins), self.stacks.limit),
                      Carry(request, label, destination), self.finished)

    def release(self, request):
        if self.held is None or request != self.held.request:
            raise ValueError("no matching pick")
        bins = list(self.stacks.bins)
        bins[self.held.destination] += (self.held.label,)
        return Ledger(Stacks(tuple(bins), self.stacks.limit),
                      finished=self.finished | {request})
