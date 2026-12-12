SPEC = '''
lowbit_dominance_online_update(ops)

ops is a list of operation tuples. Each tuple is either:
  ("I", x, y)  -- insert the point (x, y) into the current set;
  ("Q", x, y)  -- ask for the number of inserted points (px, py) such that px <= x and py <= y.

Coordinates are positive integers in [1, 10^9]. Duplicate points are allowed and each inserted copy counts separately. A point equal to the query point counts as dominated.

Return a list of integers: one answer for each ("Q", x, y) operation, in the order the queries appear. Insert operations produce no output.

Input size limits: len(ops) <= 200,000. The solution must handle the largest inputs in about one second.

Worked example:
ops = [("I", 2, 3), ("I", 1, 4), ("Q", 2, 4), ("I", 2, 2), ("Q", 2, 3)]
Answers:
  first query (2, 4): both inserted points are dominated -> 2
  second query (2, 3): points (2, 3) and (2, 2) are dominated, but (1, 4) is not -> 2
return [2, 2]
'''

ENTRY = "lowbit_dominance_online_update"

def brute(ops):
    pts = []
    ans = []
    for op in ops:
        if op[0] == "I":
            pts.append((op[1], op[2]))
        elif op[0] == "Q":
            x, y = op[1], op[2]
            ans.append(sum(1 for px, py in pts if px <= x and py <= y))
        else:
            raise ValueError("unknown operation")
    return ans

def gen_small(rng):
    cases = [
        [],
        [("I", 1, 1)],
        [("Q", 1, 1)],
        [("I", 5, 5), ("Q", 5, 5)],
        [("I", 5, 5), ("I", 5, 5), ("Q", 5, 5)],
        [("I", 1, 10**9), ("I", 10**9, 1), ("Q", 10**9, 10**9)],
        [("I", 10**9, 10**9), ("Q", 1, 1)],
        [("I", 3, 4), ("Q", 2, 10), ("Q", 3, 3), ("Q", 3, 4)],
        [("I", 2, 2), ("I", 2, 2), ("I", 2, 2), ("Q", 2, 2)],
        [("I", 4, 1), ("I", 1, 4), ("Q", 4, 4), ("Q", 3, 3)],
    ]
    while len(cases) < 25:
        n = rng.randint(0, 10)
        ops = []
        for _ in range(n):
            if rng.random() < 0.55:
                ops.append(("I", rng.randint(1, 5), rng.randint(1, 5)))
            else:
                ops.append(("Q", rng.randint(1, 5), rng.randint(1, 5)))
        cases.append(ops)
    return [(ops,) for ops in cases]

def gen_large(rng):
    cases = []
    for _ in range(3):
        ops = []
        for _ in range(200_000):
            if rng.random() < 0.5:
                ops.append(("I", rng.randint(1, 10**9), rng.randint(1, 10**9)))
            else:
                ops.append(("Q", rng.randint(1, 10**9), rng.randint(1, 10**9)))
        cases.append(ops)
    return [(ops,) for ops in cases]
