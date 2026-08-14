import time

start_time = time.perf_counter()

with open("day5list.txt") as file:
    orig_polymers = list(file.read().strip())
letters = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
shortest_poly = len(orig_polymers)

def polymer_program(x):
    polymers = []
    cur_letter_lower = x
    cur_letter_upper = cur_letter_lower.upper()
    for cur_letter in orig_polymers:
        if cur_letter != cur_letter_lower:
            if cur_letter != cur_letter_upper:
                polymers.append(cur_letter)
    dupes = True
    while dupes == True:
        dupe_seen = False
        cur_spot = 0
        while cur_spot < len(polymers) - 1:
            if polymers[cur_spot].lower() == polymers[cur_spot + 1].lower():
                if polymers[cur_spot] != polymers[cur_spot + 1]:
                    polymers.pop(cur_spot + 1)
                    polymers.pop(cur_spot)
                    dupe_seen = True
                    continue
            cur_spot += 1
        if dupe_seen == False:
            final_polymer = "".join(polymers)
            dupes = False
    return len(final_polymer)

for cur_letter in letters:
    cur_poly = polymer_program(cur_letter)
    if cur_poly <= shortest_poly:
        shortest_poly = cur_poly

end_time = time.perf_counter()
execution_time = end_time - start_time
print(execution_time)
print(shortest_poly)

