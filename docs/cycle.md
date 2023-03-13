# ADR 08 · Join checks at the transfer boundary

Proposed. A single success flag hides the difference between a failed pick and an uncertain release. Retain a result with status, ledger and ordered logical events. The cycle accepts trusted local cases parsed into Python values. It has no network or hardware adapter.

```text
gears + plate → drive → timing, target and post margin
                             ↓
route preview → close feedback → held → open feedback → placed
                      ↓                      ↓
                retain source          retain custody
```

The [fixture](../examples/cycle.json) uses exactly five keys. calibration is [output turns, elapsed seconds] for this same drive. width_mm is a positive block width. post_mm is [x, y, radius] in the plate frame. close and open are arrays of [elapsed ms, degrees, mA] triples. Structural errors, invalid routes or an unresolvable target raise ValueError. No partial result is committed on those errors.

`replay(state, request, label, source, destination, case, drive=Drive())` computes contact from width to nine decimal places in degrees so floating point noise cannot flip an exact half-degree boundary, then checks through the nominal angle plus the allowed 0.5° overshoot, capped at 90°. First reject a mismatched drive. A nominal duration of 120 ms or longer returns timing before evaluating any feedback. Faster estimates still require actual samples in the replay. The estimate is a feasibility screen only. A nonpositive post margin returns blocked. A valid route only becomes a picked state after a settled close. A close fault retains the input. An open fault retains the item under hold. A settled open returns placed. Opening retraces the same planar sector. The model does not estimate a block's swept volume or confirm a physical grasp.

For the example the pivot span is 66 mm, width is 30 mm, nominal travel is 30° and the post clears by 4 mm. Four transfers should produce lime, sand, blue, rust. The alternate replay changes the final open current on move three to 400 mA. Lime and sand stay at station 2, blue remains held and rust stays at station 1. Do not issue a fourth request after the fault.

## Compare interruptions

`run_batch` consumes moves in order and returns one result per attempted move. It leaves the next input unread after any unresolved status. Invalid cases raise exceptions. Run `python3 -B -m examples.faults` to compare five one-block cases.

| Change | Terminal status | Block location |
| --- | --- | --- |
| Unchanged | placed | target |
| Tangent post | blocked | source |
| Time reaches deadline | timing | source |
| Last close sample missing | close/incomplete | source |
| Opening current trips | hold/current | held |

A blocked simulation leaves the block at its source. A failed release requires an independent inventory observation. Never infer an observed placement from the simulated prediction.
