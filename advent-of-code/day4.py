raw_list = open("day4list.txt").readlines()
rollcount = 0
count = 0
row = 0
spot = 0
epiclist = ["." * (len(raw_list) + 2)]
while row < len(raw_list):
    epiclist.append("." + raw_list[row] + ".")
    row += 1
epiclist.append("." * (len(raw_list) + 2))
row = 1
while row < len(epiclist) - 1:
    prevlist = list(epiclist[row - 1])
    curlist = list(epiclist[row])
    nextlist = list(epiclist[row + 1])
    for spot, y in enumerate(curlist):
        if y == '@':
            if prevlist[spot - 1] == '@':
                rollcount += 1
            if prevlist[spot] == '@':
                rollcount += 1
            if prevlist[spot + 1] == '@':
                rollcount += 1
            if curlist[spot - 1] == '@':
                rollcount += 1
            if curlist[spot + 1] == '@':
                rollcount += 1
            if nextlist[spot - 1] == '@':
                rollcount += 1
            if nextlist[spot] == '@':
                rollcount += 1
            if nextlist[spot + 1] == '@':
                rollcount += 1
            if rollcount < 4:
                count += 1
                rollcount = 0
            else:
                rollcount = 0
    row += 1
print(count)
