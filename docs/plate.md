# ADR 02 · Keep one dimensioned plate definition

Proposed. A hand-edited drawing is easy to inspect but can drift from the model. A native assembly keeps mates and features but ties review to a CAD installation. Use a small parameter model and a deterministic ASCII DXF. Keep the SVG as a labelled view of the default case.

![Plate drawing](../cad/layout.svg)

Use the lower left corner as (0, 0). Units are millimetres. The plate is 100 × 24. The centres lie on y = 12. The two mounting holes have diameter 4 at x = 6 and 94. The two pivot bores have diameter 6 at x = 17 and 83. The default minimum web to an outer edge is 4 mm. Between a mount and its neighbouring pivot the web is 11 − 2 − 3 = 6 mm.

`Plate(width, height, spacing, bore)` varies the envelope and pivot pattern. The mount offset and radius stay fixed. Reject nonpositive dimensions, unsupported numeric inputs and webs below the fictional 2 mm design rule. At 74 mm spacing the nearer mount and pivot just pass. Another 0.01 mm of spacing consumes the margin.

`python3 -B plate.py` writes the DXF to standard output. The [checked drawing](../cad/plate.dxf) uses four LINE and four CIRCLE entities. INSUNITS is 4. Review the layers OUTLINE, PIVOT and MOUNT in an independent viewer before relying on the import. Compare dimensions manually if a viewer ignores header units. No thickness, fit class, process allowance or load case has been specified. Do not fabricate from this model.

## Audit an exchange file

`drawing.inspect_dxf` accepts the small dialect written here. It checks units, complete framing, the ordered boundary, and the set of typed holes. Permuting the circles is harmless. A different layer, radius, missing edge or unsupported entity fails. Another CAD application may legally reorder or rewrite the boundary. Reject such a file for manual review instead of treating it as a geometric mismatch in a general DXF reader.

## Budget the remaining material

`web_budget` assumes independent bounded radial position and radius errors. The outer edge stays fixed. A hole can consume the sum of both errors near an edge. Two holes can consume twice that sum between them. At 72 mm spacing the nearest pair has a 3 mm web. Two bounds of 0.25 mm leave exactly 2 mm. A position bound of 0.26 mm leaves 1.98 mm. These illustrative bounds are unrelated to a particular machine.
