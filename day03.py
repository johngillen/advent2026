import util.aoc as aoc

part1 = 0
part2 = 0

trees = set()
squares = set()
rotsquares = set()

grid = aoc.grid()
for x, row in enumerate(grid):
    for y, char in enumerate(row):
        if char == '#':
            trees.add((x, y))

for a in trees:
    for b in trees:
        if b is a: continue
        ax, ay = a
        bx, by = b
        tx, ty = bx - ax, by - ay
        cx1, cy1 = bx - ty, by + tx; c1 = (cx1, cy1)
        dx1, dy1 = ax - ty, ay + tx; d1 = (dx1, dy1)
        cx2, cy2 = bx + ty, by - tx; c2 = (cx2, cy2)
        dx2, dy2 = ax + ty, ay - tx; d2 = (dx2, dy2)

        if all(cd in trees for cd in (c1, d1)):
            if not (tx and ty):
                squares.add(frozenset((a, b, c1, d1)))
            rotsquares.add(frozenset((a, b, c1, d1)))
            continue
        if all(cd in trees for cd in (c2, d2)):
            if not (tx and ty):
                squares.add(frozenset((a, b, c2, d2)))
            rotsquares.add(frozenset((a, b, c2, d2)))
            continue

part1 = len(squares)
part2 = len(rotsquares)

print(f'part 1: {part1}')
# aoc.post(2026, 3, 1, part1)
print(f'part 2: {part2}')
# aoc.post(2026, 3, 2, part2)
