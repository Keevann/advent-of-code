import time

start_time = time.perf_counter()

grid_max = 0
max_size = 0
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

def sum_grid(num, y, x):
    total = 0
    for y_sum in range(0 , num):
        for x_sum in range(0, num):
            total += fuel_cells[y + y_sum][x + x_sum]
    return total, num - 1

def asterisk_check(y, x):
    cur_x = 1
    max_sum = (0, 0)
    while fuel_cells[y][x + cur_x] != "*":
        cur_x += 1
    for cur_y in range(1, cur_x):
        if fuel_cells[y + cur_y][x] == "*":
            return False
    for square_range in range(cur_x):
        cur_sum = sum_grid(square_range, y , x)
        if cur_sum[0] > max_sum[0]:
            max_sum = cur_sum
    return max_sum

for y in range(1, 301):
    for x in range(1, 301):
        results = asterisk_check(y, x)
        if not results:
            continue
        total_sum, size = results
        if total_sum > grid_max:
            grid_max = total_sum
            coords = str(x) + "," + str(y) + "," + str(size)

end_time = time.perf_counter()
execution_time = end_time - start_time
print(execution_time)
print(coords)

# def asterisk_check(y ,x):
#     for y_check in range(0, 3):
#         cur_y = y + y_check
#         for x_check in range(0, 3):
#             if fuel_cells[cur_y][x + x_check] == "*":
#                 return False
#     return True
# def sum_3x3(y, x):
#     total = 0
#     for y_sum in range(0, 3):
#         cur_sum_y = y + y_sum
#         for x_sum in range(0, 3):
#             total += fuel_cells[cur_sum_y][x + x_sum]
#     return total

# for y in range(1, 301):
#     for x in range(1, 301):
#         if asterisk_check(y, x) == True:
#             cur_grid = sum_3x3(y, x)
#             if cur_grid > grid_max:
#                 grid_max = cur_grid
#                 coords = str(x) + "," + str(y)

# print(coords)