# ADR 04 · Check the whole swept region

Proposed. An endpoint check is cheap but misses an interior post. A fixed angular grid still misses shallow incursions between samples. With two straight round-ended links and a circular post, a continuous planar check is small enough to audit.

![Planar jaw sweep](../cad/stroke.svg)

Each centreline is 30 mm long with a 3 mm radius envelope. Both angles start at vertical and increase inward. The links sit above the plate in a separate conceptual plane. Their projected tip centres move toward one another. For pivot spacing S, length L and radius r the free gap is S − 2(r + L sin θ). At 0°, 30° and 90° the default gaps are 60, 30 and 0 mm. Invert that expression to find the nominal contact angle of a centred block. A crossing before the stop invalidates the linkage.

`Jaws.clearance((x, y, radius), stop)` reports a signed margin in mm. Mirror the right pivot into the left frame. The swept centreline occupies a sector. Project the post centre onto both bounding segments, clamping to the pivot and tip. Within the angular interval also compare the radial excess beyond the arc, floored at zero. Take the smaller distance over both jaws and subtract both radii. Zero counts as blocked. A negative value measures envelope overlap by this convention, not deformation.

A post centred at (32, 27) with radius 1 lies directly on the left link at 45°. Both end poses miss it. A second test puts a post at radius 33.99 and 35°. Ten-degree samples miss its 0.01 mm intrusion.

The calculation uses floating point and ideal mirrored travel. It does not cover fasteners, deflection, joint backlash or objects outside the model. Revisit the geometry for noncircular obstructions or out-of-plane motion.

## Compare more than one post

`limiting_post(posts, stop, uncertainty)` reports the zero-based index and adjusted clearance of the tightest post. Subtract a bound on post-centre displacement in any direction. This conservative bound requires no probability model. Preserve the first post on a tie so a reviewer can find it again. At 1 mm nominal clearance a 1.25 mm allowance gives −0.25 mm. Stop when the adjusted value is zero or negative.
