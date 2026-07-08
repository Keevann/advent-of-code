dimensions = []
total_area = 0
with open("day2list.txt", "r") as file:
    for line in file:
        dimensions.append(
            [int(x) for x in line.strip().split("x")]
        )
# for set in dimensions:
#     for first, second, third in [set]:
#         area = 2 * (first * second + second * third + first * third)
#         slack = min(first * second, second * third, first * third)
#         total_area += area + slack
# print(total_area)

for set in dimensions:
    for first, second, third in [set]:
        ribbon = 2 * (first + second + third - max(first, second, third))
        bow = first * second * third
        total_area += ribbon + bow
print(total_area)