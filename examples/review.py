"""Compare nominal and bounded margins for the same fictional review."""
from motion import Jaws
from plate import Plate, web_budget
from drive import Drive
from timing import duration_band, deadline_status

plate = Plate(spacing=72)
for error in (0, 0.25, 0.26):
    print(f"Position bound {error:.2f} mm | web {web_budget(plate,error,0.25):.2f} mm")
jaws = Jaws()
index, margin = jaws.limiting_post([(17,50,1),(83,47,1)],90,1.25)
print(f"Post {index} | adjusted clearance {margin:.2f} mm")
band = duration_band(Drive(),jaws,30,[(25,36),(25,12),(25,18)])
print(f"Observed {band[0]} to {band[1]} ms | deadline {deadline_status(band,120)}")
