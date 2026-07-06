file_path = "day7list.txt"
split_count = 0

with open(file_path, "r") as file:
    fixed_list = [list(line.rstrip("\n")) for line in file if line.strip()]
for row in fixed_list:
    for spot in row:
        if spot == "^":
            move = 0
            if fixed_list[row][spot - 1] == ".":
                split_count += 1
                while fixed_list[row + move][spot - 1] == ".":
                    fixed_list[row + move][spot - 1] = "|"
                    move += 1
            move = 0
            if fixed_list[row][spot + 1] == ".":
                split_count += 1
                while fixed_list[row + move][spot + 1] == ".":
                    fixed_list[row + move][spot + 1] = "|"
                    move += 1
print(split_count)