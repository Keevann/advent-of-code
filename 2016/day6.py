with open("day6list.txt") as file:
    fix_list = [list(line.strip()) for line in file]
column = 0
message = "The message is: "
while column <= len(fix_list[0]) - 1:
    cur_row_set = {}
    row = 0
    while row <= len(fix_list) - 1:
        cur_letter = fix_list[row][column]
        cur_row_set[cur_letter] = cur_row_set.get(cur_letter, 0) + 1
        row += 1
    column += 1
    # message += max(cur_row_set, key=cur_row_set.get)
    message += min(cur_row_set, key=cur_row_set.get)
print(message)