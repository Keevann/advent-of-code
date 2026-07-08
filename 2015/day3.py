file = open("day3list.txt", "r")
directions = list(file.read().strip())
# start = [0, 0]
# previous = []
# previous.append(start)
# for move in directions:
#     if move == ">":
#         start[1] += 1
#     elif move == "<":
#         start[1] -= 1
#     elif move == "^":
#         start[0] += 1
#     elif move == "v":
#         start[0] -= 1
#     previous.append(start[:])
# unique = len(set(tuple(x) for x in previous))
# print(unique)
start_santa = [0, 0]
start_robot = [0, 0]
previous = []
previous.append(start_santa)
for i in range(len(directions)):
    if i % 2 == 0:
        if directions[i] == ">":
            start_santa[1] += 1
        elif directions[i] == "<":
            start_santa[1] -= 1
        elif directions[i] == "^":
            start_santa[0] += 1
        elif directions[i] == "v":
            start_santa[0] -= 1
        previous.append(start_santa[:])
    else:
        if directions[i] == ">":
            start_robot[1] += 1
        elif directions[i] == "<":
            start_robot[1] -= 1
        elif directions[i] == "^":
            start_robot[0] += 1
        elif directions[i] == "v":
            start_robot[0] -= 1
        previous.append(start_robot[:])
unique = len(set(tuple(x) for x in previous))
print(unique)