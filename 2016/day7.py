import re

outside_list = []; inside_list = []
tls_count = 0
with open("day7list.txt") as file: #thanks bill gates
    for line in file:
        outside = re.split(r"\[[a-z]+\]", line.strip())
        inside = re.findall(r"\[([a-z]+)\]", line.strip())

        outside_list.append([list(part) for part in outside if part])
        inside_list.append([list(part) for part in inside if part])

def has_abba(x):
    for pos in range(len(x) - 3):
        char1 = x[pos]; char2 = x[pos + 1]; char3 = x[pos + 2]; char4 = x[pos + 3]
        if char1 == char4 and char2 == char3 and char1 != char2:
            return True
    return False

for outside, inside in zip(outside_list, inside_list):
    outside_abba = any(has_abba(part) for part in outside)
    inside_abba = any(has_abba(part) for part in inside)
    if outside_abba and not inside_abba:
        tls_count += 1
        
print(tls_count)