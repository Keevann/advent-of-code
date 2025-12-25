# fuck = open('day1list.txt')
# input = fuck.read()
# fixlist = []
# fixlist.extend(input.split())
# piss = 50
# count = 0
# for shit in fixlist:
#     if shit[0] == 'R':
#         piss += int(shit[1:])
#     elif shit[0] == 'L':
#         piss -= int(shit[1:])
#     if piss < 0:
#         while piss < 0:
#             piss += 100
#     elif piss > 99:
#         while piss > 99:
#             piss -= 100
#     if piss == 0:
#         count += 1
# print(count)



fuck = open('day1list.txt')
input = fuck.read()
fixlist = []
fixlist.extend(input.split())
piss = 50
count = 0
for shit in fixlist:
    if shit[0] == 'R':
        for right in range(int(shit[1:])):
            piss += 1
            if piss % 100 == 0:
                count += 1
    elif shit[0] == 'L':
        for left in range(int(shit[1:])):
            piss -= 1
            if piss % 100 == 0:
                count += 1
print(count)
# print(fixlist)