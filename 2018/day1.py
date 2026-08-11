with open("day1list.txt") as file:
    numbers = list(map(int, file.read().split()))
cur_num = 0
seen = {0: 0}
while True:
    for i in numbers:
        cur_num += i
        if cur_num in seen:
            print(cur_num)
            quit()
        seen[cur_num] = 0
