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


# ranges = []
# numbers = []
# count = 0
# lister = open('day5list.txt').read().splitlines()
# for line in lister:
#     if "-" in line:
#         one, two = line.split("-")
#         ranges.append([int(one), int(two)])
# for first, second in ranges:
#     for num in range(first, second + 1):
#         numbers.append(num)
# uniques = list(set(numbers))
# print(len(uniques) + 1)

ranges = []

# 1. Read and parse the input file
with open('day5list.txt', 'r') as file:
    for line in file.read().splitlines():
        if "-" in line:
            one, two = line.split("-")
            ranges.append([int(one), int(two)])

# 2. Sort ranges by their starting values (crucial for merging)
ranges.sort(key=lambda x: x[0])

# 3. Merge overlapping and adjacent ranges
merged_ranges = []
for current in ranges:
    if not merged_ranges or merged_ranges[-1][1] < current[0]:
        # No overlap, add the new range
        merged_ranges.append(current)
    else:
        # Overlap or touch detected, merge by updating the end of the previous range
        merged_ranges[-1][1] = max(merged_ranges[-1][1], current[1])

# 4. Sum up the counts of unique numbers from each merged range
total_unique_numbers = 0
for first, second in merged_ranges:
    total_unique_numbers += (second - first + 1)

# 5. Print the final correct count
print(total_unique_numbers)