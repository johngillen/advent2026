import util.aoc as aoc

part1 = 0
part2 = 0

lines = aoc.lines('input/day08.txt')
_, seed = lines[0].split()
passi = aoc.iint(lines[1])
passl = aoc.iint(lines[2])

tri = lambda n: n * (n + 1) // 2
itri = lambda n: round((2 * n) ** (1 / 2))

def chari(i):
    try: return seed[i - 1]
    except:
        diff = i - len(seed)
        return chari(itri(diff) + tri(itri(diff)) - diff)

part1 = ''.join(chari(i) for i in range(passi, passi + passl))
part2 = ''.join(chari(i) for i in range(passi + 100000000000000,
                                        passi + 100000000000000 + passl))

print(f'part 1: {part1}')
# aoc.post(2026, 8, 1, part1)
print(f'part 2: {part2}')
# aoc.post(2026, 8, 2, part2)
