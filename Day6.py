with open("input.txt") as file:
    data = file.read().split("\n")

connections = {}

import numpy as np
from math import sqrt

def add(key, vals):
    if key not in connections:
        connections[key] = []
    for i in vals:
        if i not in connections[key]:
            connections[key].append(i)

    for i in vals:
        if i not in connections:
            connections[i] = []
        if key not in connections[i]:
            connections[i].append(key)
for i in data:
    split = i.split("-")
    add(int(split[0]), list(map(int, split[1].split(","))))

squares = []
found = []
for i in connections:
    for a in connections[i]:
        for b in connections[i]:
            if b != a:

                for c in connections[a]:
                    if c != i and c in connections[b]:
                        square = (i, a, c, b)
                        if sorted(square) not in found:
                            found.append(sorted(square))
                            squares.append(square)
coords = {}
s = squares[0]
coords[s[0]] = 0 + 0j
coords[s[1]] = 1 + 0j
coords[s[2]] = 1 + 1j
coords[s[3]] = 0 + 1j
def get_other(square, a, b):
    i = square.index(a)
    if square[(i + 1) % 4] == b:
        return square[(i - 1) % 4]
    return square[(i + 1) % 4]
def get_neighbours(square, squares, visited):
    setted = set(square)
    n = []
    for i in squares:
        s = set(i)
        if s == setted:
            continue
        inter = s & setted
        if len(inter) == 2 and i not in visited:
            n.append(i)
            a, b = inter
            ca = get_other(square, a, b)
            cb = get_other(square, b, a)
            oa = get_other(i, a, b)
            ob = get_other(i, b, a)

            pa, pb, pca, pcb = [coords[i] for i in [a, b, ca, cb]]
            pna = 2 * pa - pca
            pnb = 2 * pb - pcb
            coords[oa] = pna
            coords[ob] = pnb  
    return n

visited = []
queue = [s]
while queue:
    current = queue.pop(0)
    visited.append(current)
    neighbours = get_neighbours(current, squares, visited)
    for i in neighbours:
        if i not in visited + queue:
            queue.append(i)

size = int(sqrt(len(connections)))
grid = np.zeros((size, size), dtype=int)
lrow = 0
lcol = 0
for i in coords.values():
    if i.real < lrow: lrow = i.real
    if i.imag < lcol: lcol = i.imag
for i in coords:
    pos = (int(coords[i].real-lrow), int(coords[i].imag-lcol))
    grid[pos[0],pos[1]] = i
print(grid[size//2, size//2])

lights = [47 + 30j, 29 + 59j, 56 + 35j]
done = False
for i in range(2):
    for j in range(4):
        gaps = set()
        for light in range(3):
            pos = np.where(grid == light+1)
            gaps.add(lights[light] - (pos[0][0] + (pos[1][0] * 1j)))
        if len(gaps) == 1:
            done = True
            break
        grid = np.rot90(grid)
    if done:
        break
    grid = np.fliplr(grid)

light = 2026
gap = np.array([list(gaps)[0].real, list(gaps)[0].imag], dtype=int)
print(",".join(map(str, np.concatenate(np.where(grid == light)) + gap)))