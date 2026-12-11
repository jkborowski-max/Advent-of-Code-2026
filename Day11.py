with open("input.txt") as file:
    data = file.read().split("\n")

import re
def do(acc, nums, op, comp):
    nums = list((map(int, nums)))
    if comp == ">":
        if acc > nums[1]:
            if op == "+": acc += nums[0]
            if op == "-": acc = nums[0] - acc
    elif comp == "<":
        if acc < nums[1]:
            if op == "+": acc += nums[0]
            if op == "-": acc = nums[0] - acc
    elif comp == None:
        if op == "+": acc += nums[0]
        if op == "-": acc = nums[0] - acc
    return acc
acc = 2026
ins = []
for line in data:
    opp = "+" if "+" in line else "-"
    comp = re.findall(r"[><]", line)
    if not comp: comp = None
    if comp: comp = comp[0]
    num = re.findall(r"-?\d+", line)
    ins.append((opp, comp, num))
    acc = do(acc, num, opp, comp)
print(acc)

def mash(ranges):
    if not ranges: return []
    ranges.sort()
    result = [ranges[0]]
    for i in ranges[1:]:
        if i[0] <= result[-1][1] + 1:
            result[-1] = (result[-1][0], max(result[-1][1], i[1]))
        else:
            result.append(i)
    return result

def doR(acc, nums, op, comp):
    nums = list(map(int, nums))
    if comp:
        if op == "+": 
            bound = nums[0] + nums[1]
            do_c = comp
        elif op == "-":
            bound = nums[0] - nums[1]
            do_c = {">":"<","<":    ">"}[comp]
        if do_c == "<": do_range = (acc[0], min(acc[1], bound-1))
        elif do_c == ">": do_range = (max(acc[0], bound+1), acc[1])
        if comp == "<": dont_range = (max(acc[0], nums[1]), acc[1])
        elif comp == ">": dont_range = (acc[0], min(acc[1], nums[1]))
    else:
        do_range = acc
        dont_range = None
    if do_range: do_range = do_range if do_range[0] <= do_range[1] else None
    if dont_range: dont_range = dont_range if dont_range[0] <= dont_range[1] else None
    if do_range:
        if op == "+": do_range = (do_range[0] - nums[0], do_range[1] - nums[0])
        elif op == "-": do_range = (nums[0] - do_range[1], nums[0] - do_range[0])
    res = [i for i in (do_range, dont_range) if i]
    return res
    
cur = [(2026, 2026)]
c = 0
for op, comp, num in reversed(ins):
    new = []
    for i in cur:
        new.extend(doR(i, num, op, comp))
    cur = mash(new)
    c += 1
    # print(c, len(cur))

t = sum(int(i[1]) - int(i[0]) + 1 for i in cur)
print(t)