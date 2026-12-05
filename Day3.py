with open("input.txt") as file:
    data = file.read().split("\n")

import itertools

trees = []
for row in range(len(data)):
    for col in range(len(data[0])):
        if data[row][col] == "#":
            trees.append(row + (col * 1j))


combs = itertools.combinations(trees, 2)
t = 0

for i in combs:
    a, b = i
    if b.real > a.real and b.imag > a.imag:  # diag che k
        c = a.real + b.imag * 1j # rotate to horizontal
        d = b.real + a.imag * 1j
        if abs(a.real - b.real) == abs(a.imag - b.imag):
            if c in trees and d in trees:
                t += 1
print(t)

t = 0
combs = itertools.combinations(trees, 2) # this time predict the squarw
for i in combs:
    centre = (i[0] + i[1]) / 2
    gap = i[1] - centre

    c = centre + (gap * 1j) # rotate right
    d = centre + (gap * -1j) # rotate left

    if c in trees and d in trees:
        t += 1

print(t // 2)