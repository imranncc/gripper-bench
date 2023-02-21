"""Review a trusted simulated ledger before acknowledging a held label."""
from ledger import Ledger


def locations(state):
    result = {item:index for index, stack in enumerate(state.stacks.bins) for item in stack}
    if state.held:
        if state.held.label in result:
            raise ValueError("duplicated held label")
        result[state.held.label] = "held"
    return result
