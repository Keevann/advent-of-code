with open("day3list.txt") as file:
    numbers = [list(file.split()) for file in file]
valid_triangles = 0; row = 0
while row < len(numbers):
    column = 0
    while column <= 2:
        if int(numbers[row][column]) + int(numbers[row + 1][column]) > int(numbers[row + 2][column]) and int(numbers[row][column]) + int(numbers[row + 2][column]) > int(numbers[row + 1][column]) and int(numbers[row + 1][column]) + int(numbers[row + 2][column]) > int(numbers[row][column]):
            valid_triangles += 1
        column += 1
    row += 3
print(valid_triangles)
    # for a, b, c in numbers:
#     if int(a) + int(b) > int(c) and int(a) + int(c) > int(b) and int(b) + int(c) > int(a):
#         valid_triangles += 1
# print(valid_triangles)