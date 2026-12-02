import re

with open("input.txt") as file:
    data = file.read().split("\n")

data = list(map(int, data))

n = {}
for i in data:
    if i in n:
        n[i] += 1
    else:
        n[i] = 1

keys = n.keys()
vals = n.values()
x = lambda x: x[1]
l = zip(keys, vals)
l = sorted(l, key=x, reverse=True)

print(l[0][0] * l[1][0] * l[2][0])
l = sorted(l, key=x, reverse=False)

print(l[0][0] * l[1][0] * l[2][0])
