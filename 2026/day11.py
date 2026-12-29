with open("day11list.txt") as file:
    instructions = [list(line.strip().split()) for line in file]

acc = 2026

def if_cond(acc, than_sym, cond_num):
    if than_sym == "<":
        return acc < cond_num
    elif than_sym == ">":
        return acc > cond_num

for line in instructions:
    if len(line) == 9:
        if if_cond(acc, line[7], int(line[8])) == False:
            continue

    if line[3] == "+":
        acc += int(line[4])
    elif line[3] == "-":
        if line[2] == "acc":
            acc -= int(line[4])
        else:
            acc = int(line[2]) - acc

print(acc)


