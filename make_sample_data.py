# make_sample_data.py
# Creates bus_data.csv: 150 sample school bus trips for BusAlert AI.
# Based on what the bus driver and transport in-charge said:
# heavy traffic and rain cause most delays; long routes with many stops add a little.
# Replace this file's output with real records from the transport register when you have them.

import random
import csv

random.seed(7)  # same data every time the program runs

rows = []
for trip in range(150):
    rain = 1 if random.random() < 0.3 else 0          # about 3 in 10 days are rainy
    traffic = random.choice([1, 1, 2, 2, 2, 3])       # medium traffic is most common
    distance = random.randint(3, 20)                  # route length in km
    stops = random.randint(4, 15)                     # number of stops

    # Chance that the bus is late
    chance = 0.05
    if traffic == 2:
        chance += 0.15
    if traffic == 3:
        chance += 0.80
    if rain == 1:
        chance += 0.60
    if distance > 14:
        chance += 0.10
    if stops > 11:
        chance += 0.10

    status = "Late" if random.random() < chance else "On Time"
    rows.append([rain, traffic, distance, stops, status])

with open("bus_data.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Rain", "Traffic", "Distance_km", "Stops", "Status"])
    writer.writerows(rows)

print("bus_data.csv created with", len(rows), "trips")
