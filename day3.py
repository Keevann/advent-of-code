fuck = open('day3list.txt')
input = fuck.read()
fixlist = []
fixlist.extend(input.split()) #create unique entry in list for every number
spot1 = 0
spot2 = 1
curmax = 0
total = 0
for x in fixlist: 
    newlist = list(str(x)) #make new list splitting up every digit of current entry
    while spot2 <= (len(newlist) - 1):
        while spot1 < spot2:
            number1 = int(newlist[spot1]) 
            number2 = int(newlist[spot2])
            numbercombined = (number1 * 10) + number2
            if numbercombined > curmax:
                curmax = numbercombined
            spot1 += 1
        spot1 = 0 #reset
        spot2 += 1 #move right digit over 1
    spot2 = 1
    total += curmax
    curmax = 0
print(total)

