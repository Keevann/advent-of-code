with open("day3list.txt") as file:
    trees = [list(line.strip()) for line in file]

x_len = len(trees[0]) - 1
y_len = len(trees) - 1
total = 0

def tree_search(y, x):
    squares = 0
    min_len = min(y_len - y, x_len - x)
    if min_len <= 0:
        return 0
    else:
        for num in range(1, min_len + 1):
            a = trees[y][x + num]
            b = trees[y + num][x]
            c = trees[y + num][x + num]
            if a == b == c == "#":
                squares += 1
    return squares
    
for y in range(len(trees)):
    for x in range(len(trees[y])):
        if trees[y][x] == "#":
            total += tree_search(y, x)

print(total)