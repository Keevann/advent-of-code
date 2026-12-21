from collections import defaultdict

with open("day6list.txt") as file:
    instructions = [list(line.replace(",", " ").replace("-", " ").split()) for line in file]

connections = defaultdict(list)

for line in instructions:
    for i in range(1, len(line)):
        connections[line[0]].append(line[i])
        connections[line[i]].append(line[0])

corners = [key for key, val in connections.items() if len(val) == 2]
walls = [key for key, val in connections.items() if len(val) == 3]

grid = [[corners[0]]]

row = 0
col = 0

while sum(count in row for row in grid for count in corners) < 2:
    for i in connections[grid[row][col]]:
        if len(connections[i]) == 3 and i not in grid[row]:
            grid[row].append(i)
            col += 1
            break
        elif len(connections[i]) == 2 and i not in grid[row]:
            grid[row].append(i)
            break

x_len = len(grid[0])
y_len = len(connections) // x_len

for i in range(y_len - 1):
    grid.append(["*"] * x_len)

def grid_solve(y, x):
    for i in connections[grid[y - 1][x]]:
        if not any(i in row for row in grid):
            grid[y][x] = i

for y in range(1, len(grid)):
    for x in range(len(grid[y])):
        grid_solve(y, x)

print(grid[y_len // 2][x_len // 2])

with open("day6grid.txt", "w") as file:
    for row in grid:
        line = " ".join(f"`{val}`" for val in row)
        file.write(line + "\n")
