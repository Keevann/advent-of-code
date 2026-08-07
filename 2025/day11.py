with open("day11list.txt") as file:
    lines = [line.replace(":", "").strip().split() for line in file]
data = {}
count = 0
for line in lines:
    data[line[0]] = {
        "outputs": line[1:],
    }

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

def key_check(key, seen_dac=False, seen_fft=False):
    global count
    if key == "dac":
        seen_dac = True
    if key == "fft":
        seen_fft = True
    if key == "out":
        if seen_dac and seen_fft:
            count += 1
        return
    for output in data[key]["outputs"]:
        key_check(output, seen_dac, seen_fft)

for output in data["svr"]["outputs"]:
    key_check(output)

print(count)