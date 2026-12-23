with open('03.txt') as f:
    data = [list(l.strip()) for l in f]

# data = [
#     list('#.#.#'),
#     list('.....'),
#     list('#.#.#'),
#     list('.....'),
#     list('#.#.#'),
# ]
squares = 0
for y, row in enumerate(data):
    for x, c1 in enumerate(row):
        if c1 == '.':
            continue
        for dx, c2 in enumerate(row[x + 1:], start=1):
            if c2 == '.':
                continue
            dy = dx
            try:
                if data[y + dy][x] == '#' and data[y + dy][x + dx] == '#':
                    squares += 1
            except IndexError:
                continue

part_a = squares
print(part_a)