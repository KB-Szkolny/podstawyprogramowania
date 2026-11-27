# Zadanie 4.2: predkosci przekraczajace dopuszczalny limit.

speeds = [48, 47, 54, 50, 42, 68, 39, 46]

# Lambda zostawia tylko wartosci wieksze niz 50 km/h.
too_fast = list(filter(lambda speed: speed > 50, speeds))

print("Recorded values: " + ",".join(map(str, speeds)))
print("Speed too high: " + ",".join(map(str, too_fast)))
