file_path = "day7list.txt"
split_count = 0
spot = 0
row = 0

with open(file_path, "r") as file:
    fixed_list = [list(line.rstrip("\n")) for line in file if line.strip()]
while row < len(fixed_list):
    while spot < len(fixed_list[row]):
        if fixed_list[row][spot] == "^":
            if fixed_list[row][spot - 1] == ".":
                split_count += 1
                fixed_list[row][spot - 1] = "|"
            if fixed_list[row][spot + 1] == ".":
                split_count += 1
                fixed_list[row][spot + 1] = "|"
        spot += 1
    spot = 0
    row += 1
print(split_count)