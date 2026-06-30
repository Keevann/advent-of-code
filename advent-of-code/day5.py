# ranges = []
# numbers = []
# count = 0
# lister = open('day5list.txt').read().splitlines()
# for line in lister:
#     if "-" in line:
#         one, two = line.split("-")
#         ranges.append([int(one), int(two)])
#     else:
#         numbers.append(int(line))
# for curnum in numbers:
#     for first, second in ranges:
#         if first <= curnum <= second:
#             count += 1
#             break
# print(count)


ranges = []
numbers = []
count = 0
lister = open('day5list.txt').read().splitlines()
for line in lister:
    if "-" in line:
        one, two = line.split("-")
        ranges.append([int(one), int(two)])
for first, second in ranges:
    for num in range(first, second + 1):
        numbers.append(num)
uniques = list(set(numbers))
print(len(uniques) + 1)
