from drive import Drive, Plate

drive = Drive()
print("Shaft spans (mm)", drive.common.span, drive.left.span, drive.right.span)
print("Output turns per input turn", *drive.check(Plate()))
