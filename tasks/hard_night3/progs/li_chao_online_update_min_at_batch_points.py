import random

SPEC = '''
li_chao_online_update_min_at_batch_points(initial_lines, ops, queries)

Maintain a multiset of active lines y = a*x + b, where a and b are integers.
initial_lines is a list of [a, b]. ops is a list of ["add", a, b] or ["remove", a, b].
Apply ops in order: "add" increments the count of line (a, b); "remove" decrements the count of line (a, b) if it is active, otherwise it is ignored.
After all ops, for each integer query x in queries, return the minimum value of a*x + b over all active lines. If no line is active, return None for that query.
Return a list with one element per query.

Limits: len(initial_lines) <= 30000, len(ops) <= 60000, len(queries) <= 50000.
Slopes, intercepts, and query x values are integers in [-10^9, 10^9].
The solution must handle the largest sizes in about one second.

Worked example:
initial_lines = [[1, 0], [-1, 2]]
ops = [["add", 0, 5]]
queries = [0, 1, 2]
Active lines are y = x, y = -x + 2, y = 5.
At x = 0: min(0, 2, 5) = 0.
At x = 1: min(1, 1, 5) = 1.
At x = 2: min(2, 0, 5) = 0.
Return [0, 1, 0].
'''

ENTRY = "li_chao_online_update_min_at_batch_points"

def brute(initial_lines, ops, queries):
    counts = {}
    for line in initial_lines:
        a, b = line
        counts[(a, b)] = counts.get((a, b), 0) + 1
    for op in ops:
        if op[0] == "add":
            a, b = op[1], op[2]
            counts[(a, b)] = counts.get((a, b), 0) + 1
        elif op[0] == "remove":
            a, b = op[1], op[2]
            if counts.get((a, b), 0) > 0:
                counts[(a, b)] -= 1
                if counts[(a, b)] == 0:
                    del counts[(a, b)]
    active = list(counts.keys())
    out = []
    for x in queries:
        if not active:
            out.append(None)
            continue
        out.append(min(a * x + b for a, b in active))
    return out

def gen_small(rng):
    cases = [
        ([], [], [0]),
        ([[1, 2]], [], [0, 1, -1]),
        ([[1, 0], [1, 0]], [], [5]),
        ([[1, 0], [-1, 0]], [], [0]),
        ([[10**9, -10**9]], [], [1]),
        ([[0, 7]], [], [-5, 0, 5]),
        ([[2, 1]], [["remove", 2, 1]], [3]),
        ([[1, 0]], [["remove", 1, 0]], [0]),
        ([[1, 0], [2, 0]], [["remove", 1, 0]], [10]),
        ([[0, 0]], [], [10**9]),
        ([[1, 0], [-1, 2]], [], [1]),
        ([[1, 0], [1, 0]], [["remove", 1, 0]], [4]),
        ([[-5, 10**9]], [], [2]),
        ([[3, -4], [-3, 4]], [], [0, 1, 2]),
        ([[1, 100], [2, 0]], [["add", 0, 50]], [0, 50, 100]),
        ([[5, 5]], [["add", 5, 5], ["remove", 5, 5]], [10]),
        ([[-2, 10], [2, 10]], [], [-3, 0, 3]),
        ([[7, -7]], [], [-7, 0, 7]),
        ([[0, 1], [0, 2]], [], [100]),
        ([[1, -1], [-1, -1]], [], [0, 1, -1]),
    ]
    while len(cases) < 25:
        n_lines = rng.randint(0, 4)
        initial = [[rng.randint(-5, 5), rng.randint(-10, 10)] for _ in range(n_lines)]
        ops = []
        for _ in range(rng.randint(0, 6)):
            if rng.random() < 0.5 or not initial:
                ops.append(["add", rng.randint(-5, 5), rng.randint(-10, 10)])
            else:
                line = rng.choice(initial)
                ops.append(["remove", line[0], line[1]])
        queries = [rng.randint(-10, 10) for _ in range(rng.randint(1, 5))]
        cases.append((initial, ops, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        initial = [[rng.randint(-10**6, 10**6), rng.randint(-10**6, 10**6)] for _ in range(30000)]
        counts = {}
        for line in initial:
            counts[tuple(line)] = counts.get(tuple(line), 0) + 1
        ops = []
        for _ in range(60000):
            if counts and rng.random() < 0.45:
                key = rng.choice(list(counts.keys()))
                ops.append(["remove", key[0], key[1]])
                counts[key] -= 1
                if counts[key] == 0:
                    del counts[key]
            else:
                line = (rng.randint(-10**6, 10**6), rng.randint(-10**6, 10**6))
                ops.append(["add", line[0], line[1]])
                counts[line] = counts.get(line, 0) + 1
        if not counts:
            ops.append(["add", 1, 0])
        queries = [rng.randint(-10**9, 10**9) for _ in range(50000)]
        cases.append((initial, ops, queries))
    return cases
