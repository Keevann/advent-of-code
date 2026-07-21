with open("day4list.txt") as file:
    fix_list = [list(line.split()) for line in file]
total = 0
for phrase in fix_list:
    sort_list = ["".join(sorted(word)) for word in phrase]
    dupe_found = 0
    for word1 in range(len(sort_list)):
        for word2 in range(word1 + 1, len(sort_list)):
            if sort_list[word1] == sort_list[word2]:
                dupe_found = 1
    if dupe_found == 0:
        total += 1
print(total)

# for line in fix_list:
#     dupe_found = 0
#     curr_list = set()
#     for string in line:
#         if string not in curr_list:
#             curr_list.add(string)
#         else:
#             dupe_found = 1
#             break
#     if dupe_found == 0:
#         total += 1
# print(total)