with open("day7list.txt") as file:
    split_list = [list(line.split()) for line in file]

instructions = {}
finished = []
letters = ['A','B','C','D','E','F','G','H','I','J','K','L','M',
            'N','O','P','Q','R','S','T','U','V','W','X','Y','Z']

for line in split_list:
    key = line[7]
    value = line[1]
    if key not in instructions:
        instructions[key] = []
    instructions[key].append(value)

def all_finished(letter):
    if letter not in instructions:      # haha this breaks if it queries something that has no values
        return True
    for values in instructions[letter]: # check if all other branches for this letter are finished or not
        if values not in finished:
            return False
    return True

while len(finished) < 26:
    available_letters = set()
    for letter in letters:
        if letter not in finished and all_finished(letter): # recreate the list every loop make me smile
            available_letters.add(letter)                   # anything in the list will always be checked with all_finished
    cur_letter = sorted(available_letters)[0]               # so it will instantly process the first one alphabetically 
    finished.append(cur_letter)                             # and add that letter to the list of ones completed 

print("".join(finished))