from feedback import Reading, stroke

for peak in (399, 400):
    trace = [Reading(0,0,0), Reading(20,30,60), Reading(40,30,peak)]
    result = stroke(0,30,trace)
    print(f"{peak} mA   {result.reason} at {result.ms} ms   {' -> '.join(result.events)}")
