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
    elif line[2] == "falls":
        sleep_minute = int(line[1].split(":")[1])
    elif line[2] == "wakes":
        wake_minute = int(line[1].split(":")[1])
        if current_guard not in guards:
            guards[current_guard] = {m: 0 for m in range(60)}
        for minute in range(sleep_minute, wake_minute):
            guards[current_guard][minute] += 1
guard = (max(guards, key=lambda g: sum(guards[g].values())))
max_minute = int(max(guards[guard], key=guards[guard].get))
max_guard = int(guard.strip("#"))
print(max_guard * max_minute)