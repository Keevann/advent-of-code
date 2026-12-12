import heapq

with open("day1list.txt") as file:
    nums = [int(line.strip()) for line in file]

seen = dict()

for num in nums:
    if num in seen:
        seen[num] += 1
    else:
        seen[num] = 1

# top3 = heapq.nlargest(3, seen, key=seen.get)
top3 = heapq.nsmallest(3, seen, key=seen.get)
print(top3[0] * top3[1] * top3[2])