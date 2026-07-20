with open("day2list.txt") as file:
    fix_list = [list(map(int, line.split())) for line in file]

total = 0
def divide(x):
    for dividend in x:
        for divisor in x:
            if dividend % divisor == 0 and dividend != divisor:
                return dividend // divisor
            
for row in fix_list:
    total += divide(row)
print(total)




# for row in fix_list:
#     total += max(row) - min(row)
# print(total)