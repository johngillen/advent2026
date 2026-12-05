import util.aoc as aoc
from collections import defaultdict

part1 = 0
part2 = 0

lines = aoc.lines('input/day04.txt')

complexity = lambda s: len(set(c for c in s if c in 'roygbv'))

def solve(barcode):
    for m in range(1, len(barcode)):
        if all(complexity(s) <= 1 for s in [barcode[i::m] for i in range(m)]):
            return m
    return len(barcode)

part1 = sum(solve(line) for line in lines)
part2 = solve(''.join(lines))

print(f'part 1: {part1}')
# aoc.post(2026, 4, 1, part1)
print(f'part 2: {part2}')
# aoc.post(2026, 4, 2, part1)
