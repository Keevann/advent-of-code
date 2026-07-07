file_path = "day7list.txt"
split_count = 0
spot = 0
row = 0

with open(file_path, "r") as file:
    fixed_list = [list(line.rstrip("\n")) for line in file if line.strip()]
fixed_list.append(["&"] * len(fixed_list[0]))
while row < len(fixed_list):
    while spot < len(fixed_list[row]):
        if fixed_list[row][spot] == "S":
            fixed_list[row + 1][spot] = "|"
            move = 2
            while fixed_list[row + move][spot] == ".":
                fixed_list[row + move][spot] = "|"
                move += 1
        if fixed_list[row][spot] == "^" and fixed_list[row - 1][spot] == "|":
            if fixed_list[row][spot - 1] == ".":
                split_count += 1
                fixed_list[row][spot - 1] = "|"
                move = 1
                while fixed_list[row + move][spot - 1] == ".":
                    fixed_list[row + move][spot - 1] = "|"
                    move += 1
            if fixed_list[row][spot + 1] == ".":
                split_count += 1
                fixed_list[row][spot + 1] = "|"
                move = 1
                while fixed_list[row + move][spot + 1] == ".":
                    fixed_list[row + move][spot + 1] = "|"
                    move += 1
        spot += 1
    spot = 0
    row += 1
print(split_count)

with open("outputday7.txt", "w") as f:
    for row in fixed_list:
        f.write("".join(row) + "\n")