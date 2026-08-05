with open("day6list.txt") as file:
    numbers = list(map(int, file.read().split()))
print(numbers)
seen = []
while tuple(numbers) not in seen:
    seen.append(tuple(numbers))
    max_num = max(numbers)
    max_index = numbers.index(max_num)
    numbers[max_index] = 0
    while max_num > 0:
        max_index += 1
        if max_index >= len(numbers):
            max_index = 0
        numbers[max_index] += 1
        max_num -= 1
print(len(seen))
print(len(seen) - int((seen.index(tuple(numbers)))))