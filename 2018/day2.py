with open("day2list.txt") as file:
    ids = [list(line.strip()) for line in file]
final_id = "the epic thing is "
for id1 in ids:
    for id2 in ids:
        cur_diff = 0
        for i in range(len(id1)):
            if id1[i] != id2[i]:
                cur_diff += 1
        if cur_diff == 1:
            for i in range(len(id1)):
                if id1[i] == id2[i]:
                    final_id += id1[i]
            print(final_id)
            quit()

# two_letter = 0 
# three_letter = 0
# for line in ids:
#     cur_id = {}
#     for char in line:
#         if char not in cur_id:
#             cur_id[char] = 0
#         cur_id[char] += 1
#     if 2 in cur_id.values():
#         two_letter += 1
#     if 3 in cur_id.values():
#         three_letter += 1
# print(two_letter * three_letter)
