from drive import Drive
from motion import Jaws
from timing import motor_rpm, travel_ms, tip_path

drive, jaws = Drive(), Jaws()
rpm = motor_rpm(drive, jaws.plate, 25, 12)
print("Motor rpm", rpm)
print("Nominal travel (ms)", travel_ms(drive,jaws,30,rpm))
for angle, (left,right) in tip_path(jaws,30):
    print(f"{angle} deg   x {left[0]:.2f} / {right[0]:.2f}   y {left[1]:.2f} mm")
