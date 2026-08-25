def has_double(x):
    for digits in set(x):
        if x.count(digits) == 2:
            return True
    return False

# def has_double(x):
#     for position in range(1, 6):
#         if x[position] == x[position - 1]:
#             return True
#     return False

def has_ascend(x):
    for position in range(1, 6):
        if int(x[position]) < int(x[position - 1]):
            return False
    return True

count = 0 
for number in range(272091, 815433):
    if has_double(str(number)) and has_ascend(str(number)):
        count += 1

print(count)