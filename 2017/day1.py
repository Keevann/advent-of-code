with open("day1list.txt") as file:
    fix_list = list(file.read().strip())
sum = 0; half = len(fix_list) // 2
for pos in range(len(fix_list) - half):
    if fix_list[pos] == fix_list[pos + half]:
        sum += int(fix_list[pos])
# if fix_list[len(fix_list) - 1] == fix_list[0]:
#     sum += int(fix_list[0])
print(sum * 2)