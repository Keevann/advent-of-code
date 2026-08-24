with open("day3list.txt") as file:
    directions = [line.replace(",", " ").split() for line in file]

def movement(path):
    x, y = 0, 0
    path_coords = set()
    for cur_spot in path:
        direction = cur_spot[0]
        distance = int(cur_spot[1:])
        while distance > 0:
            if direction == "R":
                x += 1
            elif direction == "L":
                x -= 1
            elif direction == "U":
                y += 1
            elif direction == "D":
                y -= 1
            path_coords.add((x, y))
            distance -= 1
    return path_coords

wire1_coords = movement(directions[0])
wire2_coords = movement(directions[1])

overlaps = wire1_coords & wire2_coords

min_distance = (min(abs(x) + abs(y) for x, y in overlaps))
print(min_distance)