import util.aoc as aoc
from itertools import product

part1 = 0
part2 = 0

buttons = [button[1:-1] for button in aoc.line('input/day05.txt').split()]

unknown = {0}
seen = {0}

def push(button, number=0):
    if '*' in button:
        return number * int(button[-1])
    if '/' in button:
        return number // int(button[-1])
    if '->' in button:
        return int(str(number).replace(button[0], button[-1]))
    if 'bksp' in button:
        return number // 10
    if 'oct' in button:
        return int(oct(number)[2:])
    return number * 10 + int(button)

for _ in range(3):
    unknown = {
        push(button, number) for button in buttons for number in unknown
    } - seen
    seen |= unknown
part1 = sum(seen)

while unknown:
    unknown = {
        push(button, number) for button in buttons for number in unknown
        if push(button, number) < 10000
    } - seen
    seen |= unknown
part2 = sum(seen)

print(f'part 1: {part1}')
# aoc.post(2026, 5, 1, part1)
print(f'part 2: {part2}')
# aoc.post(2026, 5, 2, part2)
