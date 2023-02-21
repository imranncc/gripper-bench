# ADR 07 · Give a picked block an explicit location

Proposed. An atomic source-to-destination move loses the interval between closing and opening. Copying an item to the target at pick time can count it twice after interruption. Keep exactly one optional carried item, with its request identifier and reserved destination.

`Stacks(bins, limit)` holds immutable bottom-to-top tuples. The last label is on top. Labels must be unique and nonblank. A positive integer capacity applies to each station. `move` checks a complete route. A ledger uses that preview to reject an invalid station, empty source, full target or self-transfer before any pick.

| State | Operation | New state |
| --- | --- | --- |
| Idle | Pick an expected top label under a fresh request | Source loses one, carried item owns the label |
| Carrying | Release the matching request | Target gains one, request enters the completed set |
| Carrying | Pick again or release another request | Reject, retain the previous state |
| Idle | Repeat a completed request | Reject before moving the next block |

Use `Ledger(stacks)` and retain the returned value of each operation. A rejected operation raises ValueError. Each transition scans the small inventory. No concurrent writers, persistence or restart protection are modelled. Constructing arbitrary internal states bypasses the transition contract. Revisit for durable storage or a shared station.

## Reconcile a held block

`locations` reports the station index or held for each label. For a simulated interrupted release, `reconcile` takes the pending ledger, request ID and an independently supplied bottom-to-top tuple for every station. It accepts exactly the reserved placement. An equal set of labels in a different order is insufficient. The previous ledger remains usable on rejection. A second acknowledgement fails because custody has ended. No physical recovery is inferred.
