with open("day9list.txt") as file:
    coords = [tuple(map(int, line.strip().split(","))) for line in file]
max_area = 0
for coord1 in coords:
    for coord2 in coords:
        area = (abs(coord1[0] - coord2[0]) + 1) * (abs(coord1[1] - coord2[1]) + 1)
        if area > max_area:
            max_area = area
            max_coords = (coord1, coord2)
print(max_area)
print(max_coords)