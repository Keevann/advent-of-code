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
lit_lights = []
for action, num1, num2 in fix_list:
    coorda1 = int(num1[0]); coorda2 = int(num1[1]); coordb1 = int(num2[0]); coordb2 = int(num2[1])
    if action == "toggle":
        while coorda2 <= coordb2:
            while coorda1 <= coordb1:
                if str(coorda1) + "," + str(coordb1) not in lit_lights:
                    lit_lights.append(str(coorda1) + "," + str(coordb1))
                else: 
                    lit_lights.remove(str(coorda1) + "," + str(coordb1))
                coorda1 += 1
            coorda2 += 1
    elif action == "on":
        while coorda2 <= coordb2:
            while coorda1 <= coordb1:
                if str(coorda1) + "," + str(coordb1) not in lit_lights:
                    lit_lights.append(str(coorda1) + "," + str(coordb1))
                coorda1 += 1
            coorda2 += 1
    elif action == "off":
        while coorda2 <= coordb2:
            while coorda1 <= coordb1:
                if str(coorda1) + "," + str(coordb1) in lit_lights:
                    lit_lights.remove(str(coorda1) + "," + str(coordb1))
                coorda1 += 1
            coorda2 += 1
print(len(lit_lights))