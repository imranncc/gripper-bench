# ADR 03 · Match both branches to the drawing

Proposed. A ratio check alone accepts equal speeds in the same direction. A fit check alone accepts mismatched speeds. Check both against separate requirements before interpreting travel.

![Separate ideal shaft planes](../cad/drive.svg)

| Plane | Input to output teeth | Shaft offsets in mm | Signed stage gain |
| --- | --- | --- | --- |
| Common | 18 → 36 | 0, 13.5 | −½ |
| Left | 20 → 18 → 18 → 40 | 0, 9.5, 18.5, 33 | −½ |
| Right | 20 → 36 → 40 | 0, 14, 33 | +½ |

All modules are ½ mm. Imagine three parallel gear planes. A shared shaft at x = 50 carries the common output and the two branch inputs. The output centres lie at 50 − 33 = 17 and 50 + 33 = 83. These are the pivot bores on the [plate](plate.md). The common drive and shared shaft require their own support outside this two-pivot drawing.

`Drive.check(plate)` compares the common span with its independent target and each branch with half the pivot spacing. It multiplies the signed stage gains without intermediate rounding. It requires a positive left quarter turn and a negative right quarter turn per positive motor turn, with counterclockwise positive viewed from above. Closing therefore uses the opposite motor direction. Timing uses magnitudes.

Replace the left idler pair with the right train. Both paths still fit, yet both outputs rotate the same way. Changing the right endpoints to 22 and 38 teeth preserves the span and sign while changing the ratio. The tests reject both.

Separate planes avoid an assumption of coplanar gears at the same centre. This topology describes ideal shafts. There is no claim about face widths, supports, backlash, axial interference, contact stress or feasible tooth profiles. Revisit with a constrained assembly and load data.

## Compare options without changing the reference

`Drive.alternatives` substitutes each proposed right path in a fresh drive and returns its first failed constraint or fits, in input order. A right branch copied from the left fails direction. The common train used as a right branch fails spacing. Keep the original unchanged for comparison.

The diagram uses eight drawing units per millimetre. The left path begins at 450 and moves toward decreasing x. Its second idler sits at 450 − 8 × 18.5 = 302. Checking the last shaft alone would miss an error in the middle of the train. The drawing test reads all nine pitch circles.
