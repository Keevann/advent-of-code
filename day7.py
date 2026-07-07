file_path = "day7list.txt"
split_count = 0
spot = 0
row = 0
split_check = 0

with open(file_path, "r") as file:
    fixed_list = [list(line.rstrip("\n")) for line in file if line.strip()]
fixed_list.append(["&"] * len(fixed_list[0]))
while row < len(fixed_list):
    while spot < len(fixed_list[row]):
        if fixed_list[row][spot] == "S" and fixed_list[row + 1][spot] == ".":
            fixed_list[row + 1][spot] = "|" #creating initial beam from S
            move = 2
            while fixed_list[row + move][spot] == ".":
                fixed_list[row + move][spot] = "|" #continues beam from S until first spit
                move += 1
        if fixed_list[row][spot] == "^" and fixed_list[row - 1][spot] == "|": #checks for split and beam from above
            if fixed_list[row][spot - 1] == "|" and fixed_list[row][spot + 1] == "|": 
                split_check += 100
            if fixed_list[row][spot - 1] == ".": #checks for empty space to the left
                split_check += 1
                fixed_list[row][spot - 1] = "|"
                move = 1
                while fixed_list[row + move][spot - 1] == ".": #repeats left beam going down until split
                    fixed_list[row + move][spot - 1] = "|"
                    move += 1
            if fixed_list[row][spot + 1] == ".": #checks for empty space to the right
                split_check += 1
                fixed_list[row][spot + 1] = "|"
                move = 1
                while fixed_list[row + move][spot + 1] == ".": #repeats right beam going down until split
                    fixed_list[row + move][spot + 1] = "|"
                    move += 1
            if split_check > 0: #reset the check if a split was made 
                    split_count += 1
                    split_check = 0
        spot += 1
    spot = 0 #reset the spot counter for the next row
    row += 1
print(split_count)

with open("outputday7.txt", "w") as f: #i like visualizing and being epic and gay and bubby moment
    for row in fixed_list:
        f.write("".join(row) + "\n")