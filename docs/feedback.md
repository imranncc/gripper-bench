# ADR 06 · Evaluate feedback before accepting a stop

Proposed. Elapsed time alone cannot show that a jaw arrived. One position sample can bounce. Require two consecutive in-band samples and let a current or timing fault win on the confirming sample. This trades response time for an observable rejection rule.

`stroke(start, target, readings)` classifies one prerecorded interval. Each Reading carries elapsed integer milliseconds, an angle in degrees and nonnegative integer milliamps. Values and limits are fictional. This code reads no electronics and emits only strings.

| Order | Check | Failure |
| --- | --- | --- |
| 1 | Travel in 0–90°, start and target more than 1° apart | Reject configuration |
| 2 | First sample at 0 ms within 0.5° of start | origin |
| 3 | Subsequent time increases by 1–25 ms | clock |
| 4 | Elapsed time below 120 ms, current below 400 mA | timeout or current |
| 5 | Overshoot and retreat from furthest progress at most 0.5° | overshoot or reversal |
| 6 | Two consecutive readings within ±0.5° of target | Otherwise continue until incomplete |

Malformed readings stop as invalid. No valid start yields only off. After a valid start every terminal result ends with off. The first terminal observation ends the interval. Later readings are outside this model. Distinct strokes have independent clocks. Off describes the logical trace only. No brake behaviour, current calibration, thermal margin, switch wiring or safe reversal delay has been tested.

For the [signal example](../examples/signals.py) change only the last current from 399 to 400. The same 30° endpoint changes from settled to current. Revisit when actual sampling jitter, sensor error and failure behaviour are known.

## Review an overlong capture

`inspect_capture` returns the terminal verdict and the number of records after it. Supply a finite trace. A repeated timestamp after a trip still counts as a trailing record. The count measures consumption order, independent of clock quality. Keep these records for diagnosis and never use them to reverse a trip.
