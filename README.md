# Gripper bench

Can two gear trains fit the same plate and still turn the jaws the wrong way? Check the pitch geometry, then trace a block from its source to a gripper that may fail to release it.

## Run the integrated example

Use Python 3.10 or later from the repository root. The standard library is enough. No device, account or CAD software is required.

```sh
python3 -B cycle.py
python3 -B -m unittest discover -v
```

```text
placed | stack lime sand blue rust | held none
hold/current | stack lime sand | held blue
```

Read the stack from bottom to top. Both runs use [the same fictional fixture](examples/cycle.json). Only the final opening current on move three changes. At 400 mA the item stays in custody and move four never starts. The [cycle contract](docs/cycle.md) explains why the same reported angle produces two outcomes.

One Train model supplies both shaft spacing and signed rotation. The checked drive and pivot plate determine whether the jaw motion fits the design. Sampled feedback controls when the simulated ledger may move a block.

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

## Limits

This model assumes ideal gears, planar travel, fictional electrical readings and labelled blocks. It cannot certify a physical grip, manufacturing fit or protective circuit. See [diagnosis](runbooks/replay.md) and [reporting](SECURITY.md).

## Challenge the assumptions

Run `python3 -B -m examples.review` for a plate tolerance study, a displaced post and three calibration observations. Run `python3 -B -m examples.faults` to see which failures leave a block at its source and which leave it held. The [reconciliation procedure](docs/ledger.md) requires an independent record of station order before accepting a delayed acknowledgement.

## Try an inventory check

- [Idler inventory](docs/stock.md) checks which layouts fit the available parts without spending a copy twice.
