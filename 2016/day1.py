def epic():
    with open("day1list.txt") as file:
        directions = file.read().replace(",", "").split()
    facing = 0; x = 0; y = 0; total = 0; locations = set()
    for move in directions:
        turn = move[0]
        distance = int(move[1:])
        if move[0] == "R":
            facing += 90
        elif move[0] == "L":
            facing -= 90
        while distance > 0:
            if facing % 360 == 0:
                y += 1
            elif facing % 360 == 90:
                x += 1
            elif facing % 360 == 180:
                y -= 1
            elif facing % 360 == 270:
                x -= 1
            cur_location = (x, y)
            if cur_location not in locations:
                locations.add(cur_location)
            elif cur_location in locations:
                print(abs(x) + abs(y))
                return
            distance -= 1
epic()
