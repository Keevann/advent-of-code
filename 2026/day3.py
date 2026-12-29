with open("day3list.txt") as file:
    trees = [list(line.strip()) for line in file]

x_len = len(trees[0])
y_len = len(trees)
total = 0

def tlc2trc(y, x):
    squares = 0
    for cur_y in range(y, y_len):
        for cur_x in range(x + 1, x_len):
            if trees[cur_y][cur_x] == "#":
                dist_y = cur_y - y
                dist_x = cur_x - x
                squares += trc2brc(cur_y, cur_x, dist_y, dist_x)
    return squares

def trc2brc(y, x, y_rotate, x_rotate):
    cur_y = y + x_rotate
    cur_x = x - y_rotate
    if  y_len <= cur_y < 0 or y_len <= cur_y or cur_x < 0 or x_len <= cur_x:
            return 0
    elif trees[cur_y][cur_x] == "#":
        return brc2blc(cur_y, cur_x, y_rotate, x_rotate)
    else: 
        return 0

def brc2blc(y, x, y_rotate, x_rotate):
    cur_y = y - y_rotate
    cur_x = x - x_rotate
    if  cur_y < 0 or y_len <= cur_y or cur_x < 0 or x_len <= cur_x:
        return 0
    elif trees[cur_y][cur_x] == "#":
        return 1
    else: 
        return 0

for y in range(y_len):
    for x in range(x_len):
        if trees[y][x] == "#":
            total += tlc2trc(y, x)

print(total)

# x_len = len(trees[0]) - 1
# y_len = len(trees) - 1
# total = 0

# def tree_search(y, x):
#     squares = 0
#     min_len = min(y_len - y, x_len - x)
#     if min_len <= 0:
#         return 0
#     else:
#         for num in range(1, min_len + 1):
#             a = trees[y][x + num]
#             b = trees[y + num][x]
#             c = trees[y + num][x + num]
#             if a == b == c == "#":
#                 squares += 1
#     return squares
    
# for y in range(len(trees)):
#     for x in range(len(trees[y])):
#         if trees[y][x] == "#":
#             total += tree_search(y, x)

# print(total)