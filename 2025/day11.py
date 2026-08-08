import functools


with open("day11list.txt") as file:
    lines = [line.replace(":", "").strip().split() for line in file]
data = {}
total = 0
for line in lines:
    data[line[0]] = {
        "outputs": line[1:],
    }

@functools.cache
def key_check(key, seen_dac=False, seen_fft=False):

    if key == "dac":
        seen_dac = True

    if key == "fft":
        seen_fft = True

    if key == "svr":
        return 0

    if key == "out":
        if seen_dac and seen_fft:
            return 1
        return 0
    
    if key not in data:
        return 0

    count = 0
    for output in data[key]["outputs"]:
        count += key_check(output, seen_dac, seen_fft)
    
    return count

for output in data["svr"]["outputs"]:
    total += key_check(output)

print(total)



# def key_check(key):
#     if key == "out":
#         global count
#         count += 1
#         return True
#     elif key == "you":
#         return False
#     else:
#         for output in data[key]["outputs"]:
#             key_check(output)

# for output in data["you"]["outputs"]:
#     key_check(output)

# print(count)