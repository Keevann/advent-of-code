with open("day8list.txt") as file:
    instructions = [line.split() for line in file]

letters_list = {}
max_value = 0

for line in instructions:
    if line[0] not in letters_list:
        letters_list[line[0]] = 0

    if line[4] not in letters_list:
        letters_list[line[4]] = 0

    if line[1] == "inc":
        if line[5] == ">":
            if letters_list[line[4]] > int(line[6]):
                letters_list[line[0]] += int(line[2])

        if line[5] == "<":
            if letters_list[line[4]] < int(line[6]):
                letters_list[line[0]] += int(line[2])

        if line[5] == ">=":
            if letters_list[line[4]] >= int(line[6]):
                letters_list[line[0]] += int(line[2])

        if line[5] == "<=":
            if letters_list[line[4]] <= int(line[6]):
                letters_list[line[0]] += int(line[2])

        if line[5] == "==":
            if letters_list[line[4]] == int(line[6]):
                letters_list[line[0]] += int(line[2])

        if line[5] == "!=":
            if letters_list[line[4]] != int(line[6]):
                letters_list[line[0]] += int(line[2])

    if line[1] == "dec":
        if line[5] == ">":
            if letters_list[line[4]] > int(line[6]):
                letters_list[line[0]] -= int(line[2])

        if line[5] == "<":
            if letters_list[line[4]] < int(line[6]):
                letters_list[line[0]] -= int(line[2])

        if line[5] == ">=":
            if letters_list[line[4]] >= int(line[6]):
                letters_list[line[0]] -= int(line[2])

        if line[5] == "<=":
            if letters_list[line[4]] <= int(line[6]):
                letters_list[line[0]] -= int(line[2])

        if line[5] == "==":
            if letters_list[line[4]] == int(line[6]):
                letters_list[line[0]] -= int(line[2])

        if line[5] == "!=":
            if letters_list[line[4]] != int(line[6]):
                letters_list[line[0]] -= int(line[2])

    if letters_list[line[0]] > max_value:
        max_value = letters_list[line[0]]

print(max(letters_list.values()))
print(max_value)