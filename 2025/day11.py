with open("day11list.txt") as file:
    lines = [line.replace(":", "").strip().split() for line in file]
data = {}
count = 0
for line in lines:
    data[line[0]] = {
        "outputs": line[1:],
    }

def key_check(key):
    if key == "out":
        global count
        count += 1
        return True
    elif key == "you":
        return False
    else:
        for output in data[key]["outputs"]:
            key_check(output)

for output in data["you"]["outputs"]:
    key_check(output)

print(count)