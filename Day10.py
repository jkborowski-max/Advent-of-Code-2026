import math, sys, heapq
sys.setrecursionlimit(1000000000)
with open("input.txt") as file:
    data = file.read().split("\n\n")

robots = []
path = []
shelters = []

for r in data:
    r = r.split("\n")
    rows = len(r)
    cols = len(r[0])
    robots.append([])
    path.append([])
    shelters.append([])
    for row in range(rows):
        for col in range(cols):
            pos = row + (col * 1j)

            if r[row][col] == "@":
                robots[-1].append(pos)
                path[-1].append(pos)
            if r[row][col] == ".": path[-1].append(pos)
            if r[row][col] == "S": shelters[-1].append(pos)
def get_neighbours(pos, region):
    d = 1
    n = []
    for i in range(4):
        np = pos + d
        if np in path[region] + shelters[region]:
            n.append(np)
        d *= 1j
    return n
t = []
for region in range(len(data)):
    inst = 0
    for robot in robots[region]:
        queue = [robot]
        count = 1
        visited = []
        dist = None
        while queue:
            new_queue = []
            for p in queue:
                neighs = get_neighbours(p, region)
                for n in neighs:
                    if n in shelters[region]:
                        if not dist or count < dist: dist = count
                    if n not in visited:
                        new_queue.append(n)
                        visited.append(n)
            queue = new_queue[:]
            count += 1
        inst += dist
    t.append(inst)
# a*
def pred(cur):
    dcur = [distances[p] for p in cur]
    return max(max(dcur), math.ceil(sum(dcur) / len(dcur)))

print(math.prod(t))
directions = (1, -1, 1j, -1j)
t = 1
for region in range(len(data)):
    r = data[region].split("\n")
    key = lambda x: (x.real, x.imag)
    distances = {s: 0 for s in shelters[region][:]}
    queue = shelters[region][:]
    while queue:
        cur = queue.pop(0)
        for d in directions:
            np = cur + d
            if np in shelters[region] + path[region] and np not in distances:
                distances[np] = distances[cur] + 1
                queue.append(np)
    start = tuple(sorted(robots[region], key=key))
    i = 0
    queue = [(pred(start), 0, i, start)]
    visited = {start: 0}
    while queue:
        p, count, j, cur = heapq.heappop(queue)
        done = True
        for ro in cur:
            if ro not in shelters[region]: done = False
        if done:
            t *= count
            break
        for d in directions:
            newposs = []
            for ro in cur:
                np = ro + d
                if np in path[region] + shelters[region]:
                    newposs.append(np)
                else:
                    newposs.append(ro)
            newposs = tuple(sorted(newposs, key=key))
            if len(set(newposs)) != len(newposs):
                continue
            if newposs not in visited or count+1 < visited[newposs]:
                i += 1
                heapq.heappush(queue, (count+1+pred(newposs), count+1, i, newposs))
                visited[newposs] = count + 1

print(t)