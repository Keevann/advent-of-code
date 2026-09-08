with open("day4list.txt") as file:
    passports = [
        dict(field.split(":") for field in block.split())
        for block in file.read().split("\n\n")
    ]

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
        if 1920 <= int(line["byr"]) <= 2002:
            byr_check = True
    if "iyr" in line:
        if 2010 <= int(line["iyr"]) <= 2020:
            iyr_check = True
    if "eyr" in line:
        if 2020 <= int(line["eyr"]) <= 2030:
            eyr_check = True
    if "hgt" in line:
        if line["hgt"].endswith("cm"):
            if 150 <= int(line["hgt"][:-2]) <= 193:
                hgt_check = True
        elif line["hgt"].endswith("in"):
            if 59 <= int(line["hgt"][:-2]) <= 76:
                hgt_check = True
    if "hcl" in line:
        if line["hcl"].startswith("#") and len(line["hcl"]) == 7:
            hcl_check = True
    if "ecl" in line:
        if line["ecl"] in ["amb", "blu", "brn", "gry", "grn", "hzl", "oth"]:
            ecl_check = True
    if "pid" in line:
        if len(line["pid"]) == 9 and line["pid"].isdigit():
            pid_check = True
    if  all([byr_check, iyr_check, eyr_check, hgt_check, hcl_check, ecl_check, pid_check]):
        count += 1
        
print(count)


# with open("day4list.txt") as file:
#     passports = [block.replace(":", " ").split() for block in file.read().split("\n\n")]

# count = 0
# for line in passports:
#     byr_check = False
#     iyr_check = False
#     eyr_check = False
#     hgt_check = False
#     hcl_check = False
#     ecl_check = False
#     pid_check = False
#     if "byr" in line:
#         byr_check = True
#     if "iyr" in line:
#         iyr_check = True
#     if "eyr" in line:
#         eyr_check = True
#     if "hgt" in line:
#         hgt_check = True
#     if "hcl" in line:
#         hcl_check = True
#     if "ecl" in line:
#         ecl_check = True
#     if "pid" in line:
#         pid_check = True
#     if  all([byr_check, iyr_check, eyr_check, hgt_check, hcl_check, ecl_check, pid_check]):
#         count += 1

# print(count)
    