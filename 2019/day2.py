with open("day2list.txt") as file:
    opcodes = list(map(int, file.read().replace(",", " ").split()))
    opcodes_orig = opcodes.copy()

def opcode1(pos):
    num1 = opcodes[opcodes[pos + 1]]
    num2 = opcodes[opcodes[pos + 2]]
    tarnum = opcodes[pos + 3]
    opcodes[tarnum] = num1 + num2

def opcode2(pos):
    num1 = opcodes[opcodes[pos + 1]]
    num2 = opcodes[opcodes[pos + 2]]
    tarnum = opcodes[pos + 3]
    opcodes[tarnum] = num1 * num2

for noun in range(0, 100):
    for verb in range(0,100):
        cur_spot = 0
        opcodes = opcodes_orig.copy()
        opcodes[1] = noun
        opcodes[2] = verb
        while cur_spot != 99:
            if opcodes[cur_spot] == 1:
                opcode1(cur_spot)
            elif opcodes[cur_spot] == 2:
                opcode2(cur_spot)
            elif opcodes[cur_spot] == 99:
                break
            cur_spot += 4
        if opcodes[0] == 19690720:
            print(100 * noun + verb)
            quit()

