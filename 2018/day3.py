claims = []
seen_claims = {}

with open("day3list.txt") as file:
    for line in file:
        line = (
            line.replace("#", "")
                .replace("@", "")
                .replace(":", "")
                .replace(",", " ")
                .replace("x", " ")
        )
        parts = line.split()

        claims.append([
            int(parts[1]), # X
            int(parts[2]), # Y
            int(parts[3]), # Width
            int(parts[4]), # Height
            int(parts[0])  # ID
        ])

for claim in claims: 
    for x in range(claim[2]):
        for y in range(claim[3]):
            cur_x = claim[0] + x
            cur_y = claim[1] + y
            if (cur_x, cur_y) in seen_claims:
                seen_claims[(cur_x, cur_y)] += 1
            else:
                seen_claims[(cur_x, cur_y)] = 1

for claim in claims:
    did_overlap = False
    for x in range(claim[2]):
        for y in range(claim[3]):
            cur_x = claim[0] + x
            cur_y = claim[1] + y
            if seen_claims[(cur_x, cur_y)] > 1:
                did_overlap = True
                break
        if did_overlap == True:
            break
    if did_overlap == False:
        print(claim[4])
        quit()

# print(sum(1 for count in seen_claims.values() if count > 1))
