with open("day4list.txt") as file:
    passports = [block.replace(":", " ").split() for block in file.read().split("\n\n")]

count = 0
for line in passports:
    byr_check = False
    iyr_check = False
    eyr_check = False
    hgt_check = False
    hcl_check = False
    ecl_check = False
    pid_check = False
    if "byr" in line:
        byr_check = True
    if "iyr" in line:
        iyr_check = True
    if "eyr" in line:
        eyr_check = True
    if "hgt" in line:
        hgt_check = True
    if "hcl" in line:
        hcl_check = True
    if "ecl" in line:
        ecl_check = True
    if "pid" in line:
        pid_check = True
    if  all([byr_check, iyr_check, eyr_check, hgt_check, hcl_check, ecl_check, pid_check]):
        count += 1

print(count)
    