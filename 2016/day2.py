with open("day2list.txt") as file:
    directions = [list(file.strip()) for file in file]

grid = [['.','.','1','.','.'],
        ['.','2','3','4','.'],
        ['5','6','7','8','9'],
        ['.','A','B','C','.'],
        ['.','.','D','.','.']]
x = 1; y = 1
passcode = "The code is: "
for line in directions:
    for move in line:
        if move == "U":
            if y > 0:
                if grid[y - 1][x] != ".":
                    y -= 1
        if move == "D":
            if y < 4:
                if grid[y + 1][x] != ".":
                    y += 1
        if move == "R":
            if x < 4:
                if grid[y][x + 1] != ".":
                    x += 1
        if move == "L":
            if x > 0:
                if grid[y][x - 1] != ".":
                    x -= 1
    passcode += grid[y][x]
print(passcode)

#     grid = [['1','2','3'],
#             ['4','5','6'],
#             ['7','8','9']]
# x = 1; y = 1
# passcode = "The code is: "
# for line in directions:
#     for move in line:
#         if move == "U":
#             if y > 0:
#                 y -= 1
#         if move == "D":
#             if y < 2:
#                 y += 1
#         if move == "R":
#             if x < 2:
#                 x += 1
#         if move == "L":
#             if x > 0:
#                 x -= 1
#     passcode += grid[y][x]
# print(passcode)