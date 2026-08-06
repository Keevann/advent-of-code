programs = []
program_dict = {}

with open("day7list.txt") as file:
    for line in file:
        parts = (
            line.replace("(", "")
                .replace(")", "")
                .replace(",", "")
                .replace("->", "")
                .split()
        )

        programs.append([
            parts[0],          # program name
            int(parts[1]),     # weight
            parts[2:]          # children
        ])

for name, weight, children in programs:
    program_dict[name] = [weight, children]

all_programs = set(program_dict.keys())
all_children = set()

for program in program_dict.values():
    all_children.update(program[1])
    
root = all_programs - all_children
print(root)