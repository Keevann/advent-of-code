grid_max = 0
fuel_cells = [["*"] * 302 for line in range(302)]
for y in range(1, 301):
    for x in range(1, 301):
        rack_id = x + 10
        power_level = rack_id * y
        power_plus_grid_serial = power_level + 3613 
        power_multi_rack = power_plus_grid_serial * rack_id
        hundredth_power = (power_multi_rack // 100) % 10
        final_step = hundredth_power - 5
        fuel_cells[y][x] = final_step
fuel_cells.append("*" * (300 + 2)) 

def asterisk_check(y ,x):
    for y_check in range(0, 3):
        cur_y = y + y_check
        for x_check in range(0, 3):
            if fuel_cells[cur_y][x + x_check] == "*":
                return False
    return True
def sum_3x3(y, x):
    total = 0
    for y_sum in range(0, 3):
        cur_sum_y = y + y_sum
        for x_sum in range(0, 3):
            total += fuel_cells[cur_sum_y][x + x_sum]
    return total

for y in range(1, 301):
    for x in range(1, 301):
        if asterisk_check(y, x) == True:
            cur_grid = sum_3x3(y, x)
            if cur_grid > grid_max:
                grid_max = cur_grid
                coords = str(x) + "," + str(y)

print(coords)