fuck = open('day3list.txt')
input = fuck.read()
fixlist = []
fixlist.extend(input.split()) #create unique entry in list for every number
# spot1 = 0
# spot2 = 1
# curmax = 0
# total = 0
# for x in fixlist: 
#     newlist = list(str(x)) #make new list splitting up every digit of current entry
#     while spot2 <= (len(newlist) - 1):
#         while spot1 < spot2:
#             number1 = int(newlist[spot1]) 
#             number2 = int(newlist[spot2])
#             numbercombined = (number1 * 10) + number2
#             if numbercombined > curmax:
#                 curmax = numbercombined
#             spot1 += 1
#         spot1 = 0 #reset
#         spot2 += 1 #move right digit over 1
#     spot2 = 1
#     total += curmax
#     curmax = 0
# print(total)
number = "" 
numspot = 0
maxnumspot = 0
curmax = 0
total = 0
curnum = 0
for x in fixlist:
    splitlist = list(str(x)) #split into list
    while len(number) < 12:
        curnum = splitlist[numspot] #current number becomes the current spot in the list
        if int(curmax) < int(curnum): #if current max is less than current number
            curmax = curnum
            maxnumspot = numspot #save the spot of the current max
        elif curmax >= curnum: #if current max is greater or equal to current number just increment spot
            numspot += 1
        if 12 - (len(number)) > (len(splitlist) - (numspot)): #if remaining spots in number is greater than or equal to remaining spots in list
            number += str(curmax) #add current max to number
            curmax = 0 #reset current max
            numspot = maxnumspot + 1 #set numspot to one after the maxnumspot
    total += int(number) #add the 12 digits to total
    number = "" 
    numspot = 0
    maxnumspot = 0
    curmax = 0
print(total)

