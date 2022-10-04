# Gripper bench

Review the pitch geometry of an external gear train. Use Python 3.10 or later from the repository root with the standard library. Run `python3 -B -m unittest discover -v` to check the examples.

## Start with one train

Run `python3 -B -m examples.pitch`. A half-millimetre module and a 21-tooth idler put the last shaft at 25½ mm. The [pitch model](docs/gears.md) keeps the fractional part and distinguishes tooth counts from diameters.
