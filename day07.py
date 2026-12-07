import util.aoc as aoc
import re
import z3

part1 = 0
part2 = 0

s = z3.Solver()

xvar = lambda var: z3.Real(var + '_x')
yvar = lambda var: z3.Real(var + '_y')

for line in aoc.lines('input/day07.txt'):
    if 'at' in line:
        var, x, y = re.match(r'(\w+) is at (-?\d+),(-?\d+)', line).groups()
        s.add(xvar(var) == int(x))
        s.add(yvar(var) == int(y))
    if 'from' in line:
        var, dx, dy, dvar = re.match(r'(\w+) is ([-+]\d+),([-+]\d+) from (\w+)', line).groups()
        s.add(xvar(var) == xvar(dvar) + int(dx))
        s.add(yvar(var) == yvar(dvar) + int(dy))
    if 'between' in line:
        var, avar, bvar = re.match(r'(\w+) is between (\w+) and (\w+)', line).groups()
        s.add(xvar(var) == (xvar(avar) + xvar(bvar)) / 2)
        s.add(yvar(var) == (yvar(avar) + yvar(bvar)) / 2)

s.check()
m = s.model()

part1 = (m[xvar('SHOVEL')], m[yvar('SHOVEL')])
part2 = (m[xvar('X')], m[yvar('X')])

print(f'part 1: {part1}')
# aoc.post(2026, 7, 1, part1)
print(f'part 2: {part2}')
# aoc.post(2026, 7, 2, part2)
