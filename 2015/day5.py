with open("day5list.txt") as file:
    lines = [line.strip() for line in file]
cleaned = []
nice_strings = 0
for i in lines:
    cleaned.append(list(i))
# for i in cleaned:
#     vowelcount = 0
#     nice_check = 0
#     naughty_string = 0
#     dupe_check = 0
#     for x in i:
#         if x in ("a", "e", "i", "o", "u"):
#             vowelcount += 1
#     for letters in range(len(i) - 1):
#         if i[letters] == i[letters + 1]:
#             dupe_check = 1
#             break
#     for letters in range(len(i) - 1):
#         pair = i[letters] + i[letters + 1]
#         if pair in ("ab", "cd", "pq", "xy"):
#             naughty_string = 1
#             break
#     if vowelcount >= 3 and naughty_string == 0 and dupe_check == 1:
#         nice_strings += 1
# print(nice_strings)

for i in cleaned:
    pair_check = 0 
    double_check = 0
    for letters in range(len(i) - 2):
        if i[letters] == i[letters + 2]:
            pair_check += 1
            break
    for letters in range(len(i) - 1):
        first_pair = i[letters] + i[letters + 1]
        move = letters + 2
        while move < len(i) - 1:
            second_pair = i[move] + i[move + 1]
            if first_pair == second_pair:
                double_check += 1
                break
            else: 
                move += 1
    if pair_check >= 1 and double_check >= 1:
        nice_strings += 1
print(nice_strings)
