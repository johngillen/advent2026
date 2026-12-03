import util.aoc as aoc
from itertools import permutations

part1 = 0
part2 = 0

line = aoc.lines()[0]

def distcalc(program):
    wheel = 'roygbvroygbv'
    pos = 'r'
    dist = 0
    for char in program:
        a = wheel.index(pos)
        b = wheel.index(char, a + 1)
        dist += b - a
        pos = char
    return dist

maxdist = 0
for perm in permutations('roygbv'):
    tmp = distcalc(sorted(line, key=perm.index))
    if tmp > maxdist: maxdist = tmp

part1 = distcalc(line)
part2 = maxdist

print(f'part 1: {part1}')
# aoc.post(2026, 2, 1, part1)
print(f'part 2: {part2}')
# aoc.post(2026, 2, 2, part2)
