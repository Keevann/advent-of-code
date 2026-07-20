def spiral(x):
    if x == 1:
        return 0
    cur_spot = 1; multi = 1; layers = 0
    while cur_spot <= x:
        layers += 1
        if cur_spot + multi * 8 <= x:
            cur_spot += multi * 8
        else:
            side_length = multi * 2
            while cur_spot + side_length <= x:
                cur_spot += side_length
            middle = cur_spot + side_length // 2
            distance = abs(x - middle)
            return distance + layers
        multi += 1

print(spiral(325489))