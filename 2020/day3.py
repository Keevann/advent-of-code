with open("day3list.txt") as file:
    forest = [list(line.replace("\n", "")) for line in file]


def treeFinder(x, y):
    x_spot = 0
    y_spot = 0
    count = 0
    while y_spot <= len(forest) - 1:
        if forest[y_spot][x_spot] == "#":
            count += 1
        x_spot += x
        if x_spot >= len(forest[0]):
            x_spot -= len(forest[0])
        y_spot += y
    return count

print(
    treeFinder(1, 1) *
    treeFinder(3, 1) *
    treeFinder(5, 1) *
    treeFinder(7, 1) *
    treeFinder(1, 2)
)

# x = 0
# count = 0

# for line in range(len(forest)):
#     if forest[line][x] == "#":
#         count += 1
#     x += 3
#     if x >= len(forest[line]):
#         x -= len(forest[line])

# print(count)