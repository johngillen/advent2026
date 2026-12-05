import util.aoc as aoc
from collections import defaultdict
from math import prod

part1 = 0
part2 = 0

id = defaultdict(int)

for line in aoc.lines('input/day01.txt'):
    id[int(line)] += 1

id = sorted(id, key=id.get)

part1 = prod(id[-3:])
part2 = prod(id[:3])

print(f'part 1: {part1}')
# aoc.post(2026, 1, 1, part1)
print(f'part 2: {part2}')
# aoc.post(2026, 1, 2, part2)
