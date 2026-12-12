import collections

SPEC = '''
online_convex_hull_batch_with_deletes(ops)

ops is a list of operations. Each operation is a list:
  ["ins", x, y]                 insert one copy of point (x, y)
  ["del", x, y]                 delete one copy of point (x, y); if absent, do nothing
  ["query", dx, dy, mode]       query the current multiset of points

Maintain a multiset of points. For a query, compute val = x*dx + y*dy for every
point currently present. If mode is "max", return a point attaining the largest
val; if mode is "min", return a point attaining the smallest val. If several
points attain the same extreme val, return the lexicographically smallest point
[x, y]. If the multiset is empty, return None.

Return a list containing one answer per query, in query order, each answer being
[x, y] or None.

Limits: len(ops) <= 50000. Coordinates and query directions are integers with
absolute value <= 10^9. The solution must handle the largest inputs in about a
second.

Worked example:
ops = [
  ["ins", 1, 2],
  ["ins", 2, 1],
  ["ins", 3, 3],
  ["query", 1, 1, "max"],
  ["query", 1, 1, "min"],
  ["del", 3, 3],
  ["query", 1, 1, "max"],
  ["query", 1, 1, "min"]
]
Answers: [[3, 3], [1, 2], [1, 2], [1, 2]]
'''

ENTRY = "online_convex_hull_batch_with_deletes"


def brute(ops):
    counts = collections.Counter()
    answers = []
    for op in ops:
        kind = op[0]
        if kind == "ins":
            counts[(op[1], op[2])] += 1
        elif kind == "del":
            key = (op[1], op[2])
            if counts.get(key, 0) > 0:
                counts[key] -= 1
                if counts[key] == 0:
                    del counts[key]
        elif kind == "query":
            dx, dy, mode = op[1], op[2], op[3]
            best_val = None
            best_point = None
            for p in counts:
                val = p[0] * dx + p[1] * dy
                if best_val is None:
                    best_val = val
                    best_point = p
                    continue
                if mode == "max":
                    better = (val > best_val) or (val == best_val and p < best_point)
                else:
                    better = (val < best_val) or (val == best_val and p < best_point)
                if better:
                    best_val = val
                    best_point = p
            if best_point is None:
                answers.append(None)
            else:
                answers.append([best_point[0], best_point[1]])
    return answers


def gen_small(rng):
    ops_list = [
        [],
        [["query", 1, 0, "max"]],
        [["ins", 0, 0], ["query", 1, 0, "max"]],
        [["ins", 1, 2], ["query", 1, 0, "max"]],
        [["ins", 1, 2], ["ins", 1, 2], ["del", 1, 2], ["query", 1, 0, "max"]],
        [["ins", 1, 2], ["ins", 1, 2], ["del", 1, 2], ["del", 1, 2], ["query", 1, 0, "max"]],
        [["ins", 2, 0], ["ins", -2, 0], ["query", 1, 0, "max"]],
        [["ins", 2, 0], ["ins", -2, 0], ["query", 1, 0, "min"]],
        [["ins", 1, 1], ["ins", 2, 2], ["query", 1, 1, "max"]],
        [["ins", 1, 2], ["ins", 2, 1], ["query", 1, 1, "max"]],
        [["ins", 1, 2], ["ins", 2, 1], ["query", 1, 1, "min"]],
        [["ins", 5, 5], ["del", 5, 5], ["query", 1, 0, "max"]],
        [["del", 9, 9], ["query", 1, 0, "max"]],
        [["ins", -3, 4], ["query", -1, 0, "max"]],
        [["ins", -3, 4], ["query", 0, -1, "max"]],
        [["ins", 3, -4], ["query", 0, 1, "min"]],
        [["ins", 0, 0], ["ins", 10, 0], ["ins", 0, 10], ["ins", 10, 10], ["query", 1, 1, "max"]],
        [["ins", 0, 0], ["ins", 10, 0], ["ins", 0, 10], ["ins", 10, 10], ["query", -1, -1, "min"]],
        [["ins", 4, 1], ["ins", 1, 4], ["query", 1, -1, "max"]],
        [["ins", 4, 1], ["ins", 1, 4], ["query", 1, -1, "min"]],
        [["ins", 7, 7], ["ins", 7, 7], ["ins", 7, 7], ["del", 7, 7], ["query", 1, 0, "max"]],
        [["ins", -5, -5], ["ins", 5, 5], ["query", 1, 1, "min"]],
        [["ins", -5, 5], ["ins", 5, -5], ["query", 1, 1, "max"]],
        [["ins", 2, 3], ["ins", 3, 2], ["query", 2, -1, "max"]],
        [["ins", 2, 3], ["ins", 3, 2], ["query", 2, -1, "min"]],
    ]
    for _ in range(10):
        ops = []
        for _ in range(rng.randint(0, 12)):
            r = rng.random()
            if r < 0.4:
                ops.append(["ins", rng.randint(-3, 3), rng.randint(-3, 3)])
            elif r < 0.65:
                ops.append(["del", rng.randint(-3, 3), rng.randint(-3, 3)])
            else:
                ops.append(["query", rng.randint(-2, 2), rng.randint(-2, 2), rng.choice(["max", "min"])])
        ops_list.append(ops)
    return [(ops,) for ops in ops_list]


def gen_large(rng):
    out = []
    for _ in range(3):
        ops = []
        for _ in range(50000):
            r = rng.random()
            if r < 0.35:
                ops.append(["ins", rng.randint(-10 ** 9, 10 ** 9), rng.randint(-10 ** 9, 10 ** 9)])
            elif r < 0.55:
                ops.append(["del", rng.randint(-10 ** 9, 10 ** 9), rng.randint(-10 ** 9, 10 ** 9)])
            else:
                ops.append(["query", rng.randint(-10 ** 9, 10 ** 9), rng.randint(-10 ** 9, 10 ** 9), rng.choice(["max", "min"])])
        out.append((ops,))
    return out
