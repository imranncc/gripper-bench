"""Review a trusted simulated ledger before acknowledging a held label."""
from ledger import Ledger


def locations(state):
    result = {item:index for index, stack in enumerate(state.stacks.bins) for item in stack}
    if state.held:
        if state.held.label in result:
            raise ValueError("duplicated held label")
        result[state.held.label] = "held"
    return result


def reconcile(state, request, observed):
    """Accept exactly the reserved placement. Ambiguity leaves state unchanged."""
    if not isinstance(state, Ledger) or not state.held:
        raise ValueError("no pending request")
    expected = state.release(request)
    if observed != expected.stacks.bins:
        raise ValueError("station order disagrees with placement")
    return expected
