from ledger import Ledger, Stacks

state = Ledger(Stacks((("blue", "lime"), ("rust", "sand"), ()), 4))
for i, label in enumerate(("lime", "sand", "blue", "rust")):
    pending = state.pick(str(i), label, i % 2, 2)
    state = pending.release(str(i))
    print(f"{pending.held.label} -> {' / '.join(state.stacks.bins[2])}")
