import itertools

SPEC = '''
maximum_clique_unit_interval_graph_query(n, positions, ops)

You are given a dynamic unit-interval graph on integer-positioned vertices.
Vertex i has current integer position positions[i], initially given.
Two vertices are adjacent iff abs(positions[i] - positions[j]) <= 1.
A clique is a set of vertices whose positions all lie within some interval of length 1.

ops is a list of operation tuples, applied in order:
  ("update", i, v): set vertex i's position to integer v.
  ("query", l, r): report the maximum clique size of the induced subgraph on vertices whose current positions x satisfy l <= x <= r.

Return a list of integers, one answer per query, in query order.

Limits:
  n <= 20000
  ops <= 60000, with at most 30000 updates and 30000 queries
  positions and query bounds are integers in [0, 1000000]
  for queries, 0 <= l <= r <= 1000000
  updates set positions in [0, 1000000]
  all three large test cases must finish in about one second.

Worked example:
  n = 3
  positions = [0, 1, 5]
  ops = [("query", 0, 10), ("update", 2, 1), ("query", 0, 10)]
  return [2, 3]
'''

ENTRY = "maximum_clique_unit_interval_graph_query"

def brute(n, positions, ops):
    pos = list(positions)
    answers = []
    for op in ops:
        if op[0] == "update":
            _, i, v = op
            pos[i] = v
        else:
            _, l, r = op
            selected = [x for x in pos if l <= x <= r]
            best = 0
            for size in range(1, len(selected) + 1):
                found = False
                for combo in itertools.combinations(selected, size):
                    if all(abs(combo[i] - combo[j]) <= 1 for i in range(size) for j in range(i + 1, size)):
                        found = True
                        break
                if found:
                    best = size
                else:
                    break
            answers.append(best)
    return answers

def gen_small(rng):
    tuples = [
        (0, [], [("query", 0, 10)]),
        (1, [5], [("query", 0, 10)]),
        (2, [0, 0], [("query", 0, 10)]),
        (2, [0, 2], [("query", 0, 10)]),
        (3, [0, 1, 1], [("query", 0, 10)]),
        (3, [0, 1, 2], [("query", 0, 10)]),
        (4, [0, 1, 1, 2], [("query", 0, 10)]),
        (2, [0, 1], [("query", 0, 0)]),
        (2, [0, 1], [("query", 1, 1)]),
        (2, [0, 1], [("query", 0, 1), ("query", 0, 0)]),
        (2, [0, 5], [("update", 1, 1), ("query", 0, 10)]),
        (2, [0, 1], [("update", 1, 100), ("query", 0, 10)]),
        (2, [0, 1], [("query", 2, 3)]),
        (2, [0, 1], [("query", 0, 0)]),
        (5, [0, 0, 0, 1, 1], [("query", 0, 1)]),
        (5, [0, 0, 0, 2, 2], [("query", 0, 2)]),
        (6, [0, 1, 2, 3, 4, 5], [("query", 0, 5)]),
        (6, [0, 1, 1, 2, 2, 3], [("query", 0, 3)]),
        (7, [0, 1, 2, 3, 4, 5, 6], [("query", 0, 6)]),
        (8, [0, 1, 1, 1, 2, 2, 3, 3], [("query", 0, 3)]),
        (1, [0], [("update", 0, 7), ("query", 0, 10)]),
        (3, [4, 4, 4], [("query", 3, 5)]),
        (4, [0, 1, 1, 1], [("query", 0, 1), ("query", 1, 1)]),
        (5, [0, 1, 2, 3, 4], [("update", 0, 1), ("query", 0, 2)]),
    ]
    while len(tuples) < 30:
        n = rng.randint(0, 6)
        positions = [rng.randint(0, 3) for _ in range(n)]
        ops = []
        for _ in range(rng.randint(0, 8)):
            if n and rng.random() < 0.4:
                ops.append(("update", rng.randrange(n), rng.randint(0, 3)))
            else:
                l = rng.randint(0, 3)
                r = rng.randint(l, 3)
                ops.append(("query", l, r))
        tuples.append((n, positions, ops))
    return tuples

def gen_large(rng):
    out = []
    for _ in range(3):
        n = 20000
        positions = [rng.randint(0, 1000000) for _ in range(n)]
        ops = [("update", rng.randrange(n), rng.randint(0, 1000000)) for _ in range(30000)]
        for _ in range(30000):
            l = rng.randint(0, 1000000)
            r = rng.randint(l, 1000000)
            ops.append(("query", l, r))
        rng.shuffle(ops)
        out.append((n, positions, ops))
    return out
