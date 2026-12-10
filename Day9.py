with open("input.txt") as file:
    data = file.read().strip().split("\n")
directions = (1, -1, 1j, -1j)
rows, cols = len(data), len(data[0])
times = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
# wow why does this work, best solution took ages
shapes = {"#":(), ".":directions, "|":(1,-1), "-":(1j,-1j), "F":(1,1j), "7":(1,-1j), "L":(-1,1j), "J":(-1,-1j)}
shapes_rev = {frozenset(j):i for i,j in shapes.items()}

grid = {row+col*1j:set(shapes[j]) for row,i in enumerate(data) for col,j in enumerate(i)}

for part in (1, 2):
    old = {}
    while old != grid:
        old = grid.copy()
        for pos, trace in grid.items():
            if len(trace) <= 2: 
                continue
            new_poss = {d for d in trace if -d in grid.get(pos+d, ())}
            new_traces = {d for d in new_poss if len(grid[pos+d]) == 2}
            if len(new_traces) == 2: 
                new_poss = new_traces
            elif len(new_traces) == 1 and len(new_poss) > 2 and part == 2:
                cur, prev = pos+next(iter(new_traces)), pos
                while len(grid[cur]) == 2:
                    pre_t = cur
                    cur += next(iter(grid[cur]-{prev-cur}))
                    prev = pre_t
                new_poss.discard(cur-pos)
            grid[pos] = new_poss
    t = 0
    for row, i in enumerate(["".join(shapes_rev.get(frozenset(grid[r+c*1j]), ".") for c in range(cols)) for r in range(rows)]):
        for col, j in enumerate(i):
            if j not in "#.":
                t += times[j] * (row + (col * 1000) + 1)
    print(t)