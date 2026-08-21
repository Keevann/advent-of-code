with open("day1list.txt") as file:
    fuel_list = list(file.read().split())

total = 0

def fuel_formula(x):
    cur_fuel = x // 3 - 2
    if cur_fuel > 0:
        return cur_fuel + fuel_formula(cur_fuel)
    else:
        return 0

for line in fuel_list:
    total += fuel_formula(int(line))
    # total += int(line) // 3 - 2

print(total)