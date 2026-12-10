with open("input.txt") as file:
    data = file.read().split("\n")

# note: I think this has a very low chance of not working for certain inputs so if that's the case, sucks to be you

import math
p = data[0].split(" ")[1]
s = int(data[1].split(" ")[2]) + 100000000000000
s2 = s - 100000000000000
l = int(data[2].split(" ")[2])

ind = lambda x: math.floor((-1 + math.sqrt(8*(x-len(p)))) / 2)
tria = lambda x: ((x+1)/2) * x

t = math.floor(ind(s))
off = s - tria(t) - len(p)
x = 0
while len(p) <= t*2:
    a = p[x:x*2+1]
    p += a[::-1]
    x += 1
    print(f"Progress: {len(p)/(t*2)*100:.2f}%")

print(p[s2-1:s2+l-1])
print(p[t+1: t+t+3][::-1][int(off)+1: int(off + l)+1])