from datetime import datetime

with open("day4list.txt") as file:
    dates = [
        line.replace("[", "").replace("]", "").split()
        for line in file
    ]
guards = {}
dates.sort(key=lambda x: datetime.strptime(x[0] + " " + x[1], "%Y-%m-%d %H:%M"))

for line in dates:
    if line[2] == "Guard":
        current_guard = line[3]
    elif line[2] == "falls" and current_guard:
        if current_guard not in guards:
            guards[current_guard] = [0] * 60
#  