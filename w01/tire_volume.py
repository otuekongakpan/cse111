import os
import math
from datetime import date
today = date.today()

tire_width = float(input("Enter tire width in mm: "))
aspect_ratio = float(input("Enter aspect ratio: "))
wheel_diameter = float(input("Enter wheel diameter in inches: "))

volume = (math.pi * tire_width**2 * aspect_ratio * (tire_width * aspect_ratio + 2540 * wheel_diameter)) / 10000000000
volume = round(volume, 2)

if not os.path.exists("volumes.txt") or os.stat("volumes.txt").st_size == 0:
    with open("volumes.txt", "a") as volume_file:
        volume_file.write("date, width, ratio, diameter, volume\n")

with open("volumes.txt", "a") as volume_file:
    volume_file.write(f"{today}, {tire_width}, {aspect_ratio}, {wheel_diameter}, {volume}\n")

with open("volumes.txt", "r") as volume_file:
    next(volume_file)

    print()
    print(f"The approximate volume is {volume} liters")
    print()
    print("Previous entries:")
    print(f"{'Date':<12} {'Width':<8} {'Ratio':<8} {'Diameter':<10} {'Volume':<10}")
    print("-" * 50)

    for line in volume_file:
        data = line.strip().split(",")
        date_str = data[0]
        width = float(data[1])
        ratio = float(data[2])
        diameter = float(data[3])
        volume_append = float(data[4])
        print(f"{date_str:<12} {width:<8} {ratio:<8} {diameter:<10} {volume_append:<10}")

print(f"Data saved to volumes.txt")



    
