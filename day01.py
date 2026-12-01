import util.aoc as aoc
from collections import defaultdict

part1 = 0
part2 = 0

id = defaultdict(int)

for line in aoc.lines():
    id[aoc.ints(line)[0]] += 1

id = sorted(id, key=id.get)

part1 = id[-1] * id[-2] * id[-3]
part2 = id[0] * id[1] * id[2]

print(f'part 1: {part1}')
# aoc.post(2026, 1, 1, part1)
print(f'part 2: {part2}')
# aoc.post(2026, 1, 2, part2)
