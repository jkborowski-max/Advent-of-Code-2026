with open("input.txt") as file:
    data = file.read().replace("[", "").replace("]", "").split(" ")

def button(current, button):
    if button == "oct":
        num = int(oct(current)[2:])
    elif "*" in button:
        num = current * int(button[1:])
    elif "/" in button:
        num = current // int(button[1:])
    elif "-" in button:
        num = int(str(current).replace(button[0], button[-1]))
    elif button == "bksp":
        if len(str(current)) > 1:
            num = int(str(current)[:-1])
        else:
            num = 0
    else:
        num = int(str(current)+button)

    return num

import itertools

vals = set()
prods = itertools.product(data, repeat=3)
for prod in prods:
    n = 0
    for i in prod:
        n = button(n, i)
    vals.add(n)

print(sum(vals))

vals = set()
check = {0}

while check != set():
    new_check = set()
    for i in check:
        for b in data:
            r = button(i, b)
            if r not in vals:
                if len(str(r)) < 5:
                    new_check.add(r)
                    vals.add(r)
    check = new_check

print(sum(vals))