with open("day4list.txt") as file:
    lines = [line.strip() for line in file]
cleaned = []
nice_strings = 0
for i in lines:
    cleaned.append(list(i))
for i in cleaned:
    vowelcount = 0
    nice_check = 0
    naughty_string = 0
    dupe_check = 0
    for x in i:
        if x in ("a", "e", "i", "o", "u"):
            vowelcount += 1
    for letters in range(len(i) - 1):
        if i[letters] == i[letters + 1]:
            dupe_check = 1
            break
    for letters in range(len(i) - 1):
        pair = i[letters] + i[letters + 1]
        if pair in ("ab", "cd", "pq", "xy"):
            naughty_string = 1
            break
    if vowelcount >= 3 and naughty_string == 0 and dupe_check == 1:
        nice_strings += 1
print(nice_strings)