file = open("day1list.txt", "r")
split_list = list(file.read().strip())
floor = 0
pos = 0
passed = 0
for spot in split_list:
    pos += 1
    if spot == "(":
        floor += 1
    elif spot == ")":
        floor -= 1
    if floor == -1 and passed == 0:
        print("Basement reached at position: ", pos)
        passed = 1
print(floor)