# ADR 05 · Keep timing estimates independent of arrival

Proposed. Derive a nominal duration from output revolutions observed over an interval. Count complete output turns and supply elapsed seconds as positive integers or Fractions. For the same mechanism a direct output speed estimate would suffice. Exposing the motor rate makes unit conversions and direction assumptions reviewable.

`motor_rpm` checks the drive before dividing output rpm by the left gain magnitude. With 25 output turns in 12 seconds, the output turns at 125 rpm. The checked 4:1 reduction implies 500 motor rpm. `travel_ms` converts the nominal contact angle to output turns and divides by output turns per millisecond. A 30° stroke needs one twelfth of an output revolution or one third of a motor revolution. At 500 rpm this gives 40 ms. A 90° stroke takes 120 ms.

`tip_path(jaws, 10)` returns both tip centres every ten degrees including the stops. The left tip starts at (17, 42) mm and ends at (47, 12) mm. The right tip mirrors it about x = 50. These samples show the path. They cannot replace the continuous sector check.

With the same measured output and unchanged drive the ratio cancels from the duration. Changing tooth counts cannot improve a fixed observation. Reject an incompatible drive before using that calibration. The estimate ignores acceleration and load. Never treat elapsed time as a confirmed grip.

## Compare calibrations

`duration_band` keeps the minimum and maximum nominal times across input observations. It rejects an empty sample list. At 30° the samples (25, 12), (25, 18) and (25, 36) give 40, 60 and 120 ms. The observed span says nothing about the next sample. `deadline_status` reports within, mixed or late. Equality is late. An average of these observations could hide a deadline miss. This comparison is independent of the single-calibration replay.
