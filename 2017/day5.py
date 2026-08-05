with open("day5list.txt") as file:
    numbers = [int(line.strip()) for line in file]
steps = 0 
cur_spot = 0
while cur_spot < len(numbers):
    if numbers[cur_spot] >= 3:
        numbers[cur_spot] -= 1
        cur_spot += numbers[cur_spot] + 1
    elif numbers[cur_spot] < 3:
        numbers[cur_spot] += 1
        cur_spot += numbers[cur_spot] - 1
    steps += 1
print(steps)