from collections import defaultdict

with open('01.txt', 'r') as f:
    data = list(int(x) for x in f)

counts = defaultdict(int)
for num in data:
    counts[num] += 1

groups = list(sorted(counts.items(), key=lambda x: x[1], reverse=True))
a, b, c = [x[0] for x in groups[0:3]]
part_a = a * b * c
print(part_a)

groups.reverse()
a, b , c = [x[0] for x in groups[0:3]]
part_b = a * b * c
print(part_b)
