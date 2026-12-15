with open("day5list.txt") as file:
    keypad = list(file.read().strip().split(" "))

key_len = len(keypad)
assert 0 < key_len < 10

num_combos = [
    f"{num1}{num2}{num3}"
    for num1 in range(key_len)
    for num2 in range(key_len)
    for num3 in range(key_len)
]

nums_set = set()

for i in num_combos:
    cur_num = 0

    while i:
        cur = keypad[int(i[0])]

        if len(cur) == 3:
            cur = int(cur[1:-1])
            cur_num = cur_num * 10 + cur
        
        elif "*" in cur:
            cur = int(cur[2:-1])
            cur_num *= cur
        
        elif "/" in cur:
            cur = int(cur[2:-1])
            cur_num //= cur
        
        elif "bksp" in cur:
            cur_num //= 10

        elif "oct" in cur:
            cur_num = int(oct(cur_num)[2:])
        
        elif ">" in cur and cur[1] in str(cur_num):
            rep_num = str(cur_num).replace(cur[1], cur[4])
            cur_num = int(rep_num)

        i = i[1:]

    nums_set.add(cur_num)

ans = 0
for num in nums_set:
    ans += num

print(ans)