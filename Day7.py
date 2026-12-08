with open("input.txt") as file:
    data = file.read().split("\n")

import re, numpy as np

inst = []
names = set()
for i in data:
    lets = re.findall(r"[A-Z]+", i)
    nums = list(map(int, re.findall(r"-?\d+", i)))
    inst.append((lets, nums))
    names.update(lets)

quatiosn = []
ax = []
ay = []
colums = {name: i for i, name in enumerate(sorted(names))}

for i in inst:
    quatiosn.append([0]*len(colums))
    lets, nums = i
    if len(lets) == 1:
        quatiosn[-1][colums[lets[0]]] = 1
        ax.append(nums[0])
        ay.append(nums[1])
    elif len(lets) == 2:
        quatiosn[-1][colums[lets[0]]] = 1
        quatiosn[-1][colums[lets[1]]] = -1
        ax.append(nums[0])
        ay.append(nums[1])
    else:
        quatiosn[-1][colums[lets[0]]] = 2
        quatiosn[-1][colums[lets[1]]] = -1
        quatiosn[-1][colums[lets[2]]] = -1
        ax.append(0)
        ay.append(0)

quatiosn = np.array(quatiosn)
ax = np.array(ax)
ay = np.array(ay)

vx = np.linalg.lstsq(quatiosn, ax)[0]
vy = np.linalg.lstsq(quatiosn, ay)[0]

positions = {name: (vx[colums[name]], vy[colums[name]]) for name in names}

print(",".join([str(int(i)) for i in positions["SHOVEL"]]))
print(",".join([str(int(i)) for i in positions["X"]]))
