import util.aoc as aoc
from collections import defaultdict

part1 = 0
part2 = 0

graph = defaultdict(set)

for line in aoc.lines('input/day06.txt'):
    ints = aoc.uints(line)
    graph[ints[0]] |= (set(ints[1:]))
    for node in ints[1:]:
        graph[node].add(ints[0])

graphsize = len(graph) ** 0.5
corner = [node for node in graph if len(graph[node]) == 2]
known = {1: (47, 30), 2: (29, 59), 3: (56, 35)}

def bfs(node, goal = None, goaldist = None):
    queue = [node]
    seen = set()
    dist = {node: 0}

    while queue:
        next = queue.pop(0)
        seen.add(next)
        if next == goal: return dist[next]
        for neighbor in graph[next] - seen:
            if neighbor not in queue:
                queue.append(neighbor)
                dist[neighbor] = dist[next] + 1
    if goaldist:
        return {k for k, v in dist.items() if v == goaldist}
    return dist

center = bfs(corner[0], goaldist = graphsize - 1) & \
         bfs(corner[1], goaldist = graphsize - 1) & \
         bfs(corner[2], goaldist = graphsize - 1) & \
         bfs(corner[3], goaldist = graphsize - 1)

def triangulate(known, target):
    def pcoords(coord, dist):
        valid = set()
        x, y = coord
        for dx in range(0 - dist, dist + 1):
            for dy in range(0 - dist, dist + 1):
                if aoc.manhattan((x, y), (x + dx, y + dy)) == dist:
                    valid.add((x + dx, y + dy))
        return valid
    def attempt(target = None):
        targets = (graph.keys() - known.keys())
        if target: targets = set([target])
        while targets:
            target = targets.pop()
            knownvalidcoords = []
            for id, coord in known.items():
                knownvalidcoords.append(pcoords(coord, bfs(id, goal = target)))
            knownvalidcoords = set.intersection(*knownvalidcoords)
            if len(knownvalidcoords) == 1:
                return {target: knownvalidcoords.pop()}
        return None
    while not attempt(target):
        known.update(attempt())
    return attempt(target)

part1 = sum(center)
part2 = triangulate(known, 2026)[2026]

print(f'part 1: {part1}')
# aoc.post(2026, 6, 1, part1)
print(f'part 2: {part2}')
# aoc.post(2026, 6, 2, part2)
