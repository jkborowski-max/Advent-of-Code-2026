with open("input.txt") as file:
    data = file.read()

a = "roygbv"
a *= len(data)
c = "rvbgyo"
pos = 0

for i in data:
    while True:
        pos += 1
        if a[pos] == i:
            break


print(pos)
key = lambda x: c.index(x)
data = sorted(data, key=key)

pos = 0

for i in data:
    while True:
        pos += 1
        if a[pos] == i:
            break


print(pos)