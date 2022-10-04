# ADR 01 · Derive each shaft from pitch diameters

Proposed. A constant module of one makes a tooth count numerically indistinguishable from a pitch diameter. A fractional case exposes that mistake. Keep one immutable Train per collinear external gear train. Its teeth are positive integers. Its module in millimetres is a positive integer or Fraction. Decimal floats are rejected at this interface.

For (20, 21, 40) with a half millimetre module the pitch diameters are 10, 10½ and 20 mm. Start the input shaft at zero. Add the two pitch radii at each mesh. The next shafts sit at 10¼ and 25½ mm. That final coordinate is also the span. Truncating the idler loses half a millimetre. Using the tooth counts as diameters doubles the answer.

`diameters`, `centres` and `span` all refer to the same Train. A positive reduction is the last count divided by the first. The signed gain is output turns per input turn. Each external mesh reverses direction. An idler can therefore change the sign while leaving the speed magnitude unchanged.

A separate helper per exercise would make it easy to mix raw counts with millimetres. One exact model keeps intermediate values available for inspection. This assumes straight trains and a common module within each train. Revisit the sum of centre gaps when a shaft changes direction or a gear meshes internally.

For serial stages, `cascade(*trains)` multiplies signed gains across shared shafts. A 13-to-17 mesh followed by 17-to-23 and 23-to-26 meshes sends +120 rpm to −60 rpm. No rounding occurs at an intermediate shaft. Supply a new Train for each stage with a distinct driven shaft.

## Fit an idler to a fixed span

Given two endpoint gears, subtract their pitch radii from the specified span. Divide the remaining length by the module. The result must be a positive integer. For 20 and 40 teeth at module ½, 33 mm leaves 18 mm for a 36-tooth idler. A 32¾ mm request needs 35½ teeth, so `idler_for` rejects it. Rounding the catalogue choice would move the output centre.
