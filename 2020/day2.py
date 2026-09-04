with open("day2list.txt") as file:
    instructions = [
        line.replace("\n", "")
        .replace("-", " ")
        .replace(":", "")
        .split()
        for line in file
    ]

total = 0

for line in instructions:
    spot1 = int(line[0]) - 1
    spot2 = int(line[1]) - 1
    letter = line[2]
    password = tuple(line[3])
    if (password[spot1] == letter) ^ (password[spot2] == letter):
        total += 1

# for line in instructions:
#     min_count = int(line[0])
#     max_count = int(line[1])
#     letter = line[2]
#     password = tuple(line[3])
#     if min_count <= password.count(letter) <= max_count:
#         total += 1

print(total)