grid_max = 0
max_size = 0
fuel_cells = [[0] * 301 for _ in range(301)]
for y in range(1, 301):
    for x in range(1, 301):
        rack_id = x + 10
        power_level = rack_id * y
        power_plus_grid_serial = power_level + 3613 
        power_multi_rack = power_plus_grid_serial * rack_id
        hundredth_power = (power_multi_rack // 100) % 10
        final_step = hundredth_power - 5
        fuel_cells[y][x] = final_step

sat = [[0] * 301 for _ in range(301)]

for y in range(1, 301):
    for x in range(1, 301):
        sat[y][x] = (
            fuel_cells[y][x]
            + sat[y - 1][x]
            + sat[y][x - 1]
            - sat[y - 1][x - 1]
        )

best_power = -999999
best_x = 0
best_y = 0
best_size = 0

for size in range(1, 301):

    for y in range(1, 302 - size):
        for x in range(1, 302 - size):

            x2 = x + size - 1
            y2 = y + size - 1

            total = (
                sat[y2][x2]
                - sat[y - 1][x2]
                - sat[y2][x - 1]
                + sat[y - 1][x - 1]
            )

            if total > best_power:
                best_power = total
                best_x = x
                best_y = y
                best_size = size

print(f"{best_x},{best_y},{best_size}")

# for y in range(0,300):
#     for x in range(0, 300):


# BAD BAD BAD BAD BAD
# def sum_grid(num, y, x):
#     total = 0
#     for y_sum in range(0 , num):
#         for x_sum in range(0, num):
#             total += fuel_cells[y + y_sum][x + x_sum]
#     return total, num - 1

# def asterisk_check(y, x):
#     cur_x = 1
#     max_sum = (0, 0)
#     while fuel_cells[y][x + cur_x] != "*":
#         cur_x += 1
#     for cur_y in range(1, cur_x):
#         if fuel_cells[y + cur_y][x] == "*":
#             return False
#     for square_range in range(cur_x):
#         cur_sum = sum_grid(square_range, y , x)
#         if cur_sum[0] > max_sum[0]:
#             max_sum = cur_sum
#     return max_sum

# for y in range(1, 301):
#     for x in range(1, 301):
#         results = asterisk_check(y, x)
#         if not results:
#             continue
#         total_sum, size = results
#         if total_sum > grid_max:
#             grid_max = total_sum
#             coords = str(x) + "," + str(y) + "," + str(size)

# end_time = time.perf_counter()
# execution_time = end_time - start_time
# print(execution_time)
# print(coords)
# BAD BAD BAD BAD BAD 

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