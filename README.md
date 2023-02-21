# Gripper bench

Review the pitch geometry of an external gear train. Use Python 3.10 or later from the repository root with the standard library. Run `python3 -B -m unittest discover -v` to check the examples.

## Start with one train

Run `python3 -B -m examples.pitch`. A half-millimetre module and a 21-tooth idler put the last shaft at 25½ mm. The [pitch model](docs/gears.md) keeps the fractional part and distinguishes tooth counts from diameters.

## Inspect the plate

![Pivot plate](cad/layout.svg)

Inspect [the DXF](cad/plate.dxf) or run `python3 -B plate.py` to print it. [Plate dimensions](docs/plate.md) explain the web checks.

## Compare the outputs

Run `python3 -B -m examples.drive`. Both paths fit 33 mm. The [drive check](docs/drive.md) requires signed gains of +¼ and −¼. Try replacing the left path with the right. The spacing stays correct, but the jaws lose opposing motion.

## Check the middle of the stroke

![A post that intersects the moving jaw](cad/stroke.svg)

Run `python3 -B -m examples.sweep`. A 2 mm post at (32, 27) looks clear in both end poses. Within the stroke it overlaps by 4 mm. Moving the post to (17, 50) leaves 4 mm clearance. [Motion model](docs/motion.md) derives the continuous check.

## Estimate a stroke

Run `python3 -B -m examples.timing` to inspect the mirrored tip coordinates and the [calibration](docs/timing.md). A 30° stroke takes a nominal 40 ms. Arrival still needs evidence.

## Compare feedback traces

Run `python3 -B -m examples.signals`. The same endpoint settles at 399 mA and trips at 400 mA. [Signal rules](docs/feedback.md) explain the order of checks and the fictional units.

## Track each block

Run `python3 -B -m examples.custody`. Two stacks feed one destination. A picked block belongs to the gripper until release. The [ledger contract](docs/ledger.md) covers duplicate requests and rejected moves.
