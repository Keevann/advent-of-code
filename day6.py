raw_list = open("day6list.txt")
input = raw_list.read()
fixed_list = ["."]
fixed_list.extend(input.split())
spots = (len(fixed_list) - 1) / 5
curspot = 1
numlist = []
while curspot + (int(spots) * 4) <= len(fixed_list) - 1:
    numlist.append([fixed_list[curspot], fixed_list[curspot + int(spots)], fixed_list[curspot + int(spots) * 2], fixed_list[curspot + int(spots) * 3], fixed_list[curspot + int(spots) * 4]])
    curspot += 1
total = 0
for num1, num2, num3, num4, operator in numlist:
    if operator == "+":
        total += int(num1) + int(num2) + int(num3) + int(num4)
    elif operator == "-":
        total += int(num1) - int(num2) - int(num3) - int(num4)
    elif operator == "*":
        total += int(num1) * int(num2) * int(num3) * int(num4)
    elif operator == "/":
        total += int(num1) / int(num2) / int(num3) / int(num4)
print(total)
