import util.aoc as aoc

part1 = 0
part2 = 0

trees = set()
squares = set()
rotsquares = set()

grid = aoc.grid('input/day03.txt')
for x, row in enumerate(grid):
    for y, char in enumerate(row):
        if char == '#':
            trees.add((x, y))

for a in trees:
    for b in trees - {a}:
        ax, ay = a
        bx, by = b
        tx, ty = bx - ax, by - ay
        cx1, cy1 = bx - ty, by + tx; c1 = (cx1, cy1)
        dx1, dy1 = ax - ty, ay + tx; d1 = (dx1, dy1)
        cx2, cy2 = bx + ty, by - tx; c2 = (cx2, cy2)
        dx2, dy2 = ax + ty, ay - tx; d2 = (dx2, dy2)

        for abcd in ((a, b, c1, d1), (a, b, c2, d2)):
            if all(p in trees for p in abcd):
                if 0 in (tx, ty): squares.add(frozenset(abcd))
                rotsquares.add(frozenset(abcd))
            break

part1 = len(squares)
part2 = len(rotsquares)

print(f'part 1: {part1}')
# aoc.post(2026, 3, 1, part1)
print(f'part 2: {part2}')
# aoc.post(2026, 3, 2, part2)
