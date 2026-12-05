with open("input.txt") as file:
    data = file.read().split("\n")

t = 0
def check(a):
    global t
    j = 1
    good = False
    while not good:
        l = [None] * j
        c = 0
        ok = True
        for k in a:
            if l[c] == k or k == "?":
                pass
            elif l[c] == None:
                l[c] = k
            elif l[c] != None:
                ok = False
                break
            c += 1
            c %= j
        if ok:
            t += j
            break
        j += 1
        
for i in data:
    check(i)
print(t)
data = "".join(data)
t = 0
check(data)
print(t)