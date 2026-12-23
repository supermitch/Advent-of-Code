with open('02.txt') as f:
    prog_a = next(f).strip()

def run_program(program):
    colors = 'roygbv'
    idx = {x: colors.index(x) for x in colors}
    pos = 0
    d = 0
    for c in program:
        i = idx[c]
        if i > pos:
            d += i - pos
        elif i == pos:
            d += 6
        elif i < pos: 
            d += (6 - pos) + i
        pos = i
    return d

part_a = run_program(prog_a) 
print(part_a)
    
prog_b = sorted(prog_a, key=lambda x: {'r': 1, 'v': 2, 'g': 3, 'y': 4, 'o': 5}[x])
part_b = run_program(prog_b)
print(part_b)