with open("day6list.txt") as file:
    lines = [line.strip() for line in file]
fix_list = []
for x in lines:
    if "toggle" in x:
        cur = x.split()
        y = cur[1]; z = cur[3]
        y = y.split(","); z = z.split(",")
        fix_list.append([cur[0], y, z])
    elif "off" in x:
        cur = x.split()
        y = cur[2]; z = cur[4]
        y = y.split(","); z = z.split(",")
        fix_list.append([cur[1], y, z])
    elif "on" in x:
        cur = x.split()
        y = cur[2]; z = cur[4]
        y = y.split(","); z = z.split(",")
        fix_list.append([cur[1], y, z])
lit_lights = {}
for action, num1, num2 in fix_list:
    coorda1 = int(num1[0]); coorda2 = int(num1[1]); coordb1 = int(num2[0]); coordb2 = int(num2[1])
    while coorda2 <= coordb2:
        while coorda1 <= coordb1:
            light = (coorda1, coorda2)
            if action == "on":
                lit_lights[light] = lit_lights.get(light, 0) + 1
            if action == "off":
                lit_lights[light] = max(0, lit_lights.get(light, 0) - 1)
            if action == "toggle":
                lit_lights[light] = lit_lights.get(light, 0) + 2
            coorda1 += 1
        coorda2 += 1
        coorda1 = int(num1[0])
print(sum(lit_lights.values()))


# for action, num1, num2 in fix_list:
#     coorda1 = int(num1[0]); coorda2 = int(num1[1]); coordb1 = int(num2[0]); coordb2 = int(num2[1])
#     while coorda2 <= coordb2:
#         while coorda1 <= coordb1:
#             light = (coorda1, coorda2)
#             if action == "toggle":
#                 if light in lit_lights:
#                     lit_lights.remove(light)
#                 else:
#                     lit_lights.add(light)
#             if action == "on":
#                 if light not in lit_lights:
#                     lit_lights.add(light)
#             if action == "off":
#                 if light in lit_lights:
#                     lit_lights.remove(light)
#             coorda1 += 1
#         coorda2 += 1
#         coorda1 = int(num1[0])
# print(len(lit_lights))