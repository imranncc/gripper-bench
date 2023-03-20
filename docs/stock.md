# ADR 10 · Allocate idlers across two gear planes

Proposed. Run `python3 -B -m examples.stock`. The [drive](drive.md) already checks signed gains and placement. The new question is which layouts a drawer containing 17, 18, 18, 19 and 36 tooth idlers can supply.

`layouts` uses a reference train’s endpoint gears, module and signed gain. It checks one or two idlers at the requested span. Permutations matter because different orders can move an intermediate shaft. Physically indistinguishable copies count once per layout. The example yields three left pairs and one right idler. The first two left shaft offsets for the 18/18 pair are 9½ and 18½ mm from the midpoint toward the left pivot.

`allocate` subtracts the left allocation before accepting a right option. Independent searches can reuse the same last item. In the test variant, the right train needs an 18-tooth idler too. Two copies cannot supply three positions. A third copy restores the layout. The reference drive and plate must already pass their existing checks.

Stock is a tuple of at most 64 tooth counts. The example assumes interchangeable stock within the reference module. The two branches must use the same module. A separate test rejects a mixed drawer even when tooth counts fit. A real inventory would also need module, pressure angle, bore, width and material. No contact or manufacturing assessment follows from this search. Empty output means no match within this search scope.
