with open("day4list.txt") as file:
    barcodes = [list(line.strip()) for line in file]

total = 0

for line in barcodes:
    if line.count("?") <= 1:
        total += 1

#this problem makes me commit die