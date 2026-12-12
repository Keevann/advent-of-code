from collections import defaultdict

with open("day2list.txt") as file:
    instructions = list(file.read().strip())

total_len = 0
count = defaultdict(int)

for char in instructions:
    count[char] += 1

total_len += 6 * count["r"]
total_len += 6 * (count["v"] - 1) + 5
total_len += 6 * (count["b"] - 1) + 5
total_len += 6 * (count["g"] - 1) + 5
total_len += 6 * (count["y"] - 1) + 5
total_len += 6 * (count["o"] - 1) + 5

print(total_len)

# cur_spot = 1
# total_len = 0
# colors = {
#     "r": 1,
#     "o": 2,
#     "y": 3,
#     "g": 4,
#     "b": 5,
#     "v": 6
# }

# for char in instructions:
#     cur_pos = ((cur_spot - 1) % 6) + 1
#     step = ((colors[char] - cur_pos - 1) % 6) + 1

#     total_len += step
#     cur_spot += step

# print(total_len)
