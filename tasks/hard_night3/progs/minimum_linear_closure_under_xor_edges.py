SPEC = '''minimum_linear_closure_under_xor_edges(n, edges, equalities, fixed)

You are given n vertices numbered 0 through n-1. Each vertex is assigned a binary label x_i in {0, 1}.

Inputs:
- edges: a list of (u, v, w), where 0 <= u, v < n and w is a positive integer weight.
- equalities: a list of (u, v). Every listed pair must receive the same label: x_u = x_v.
- fixed: a list of (v, b), where b is 0 or 1. Every listed vertex must receive exactly b: x_v = b.

An edge (u, v, w) is xor-incompatible when x_u XOR x_v = 1, and xor-compatible when x_u XOR x_v = 0.

Return the minimum total weight of xor-incompatible edges over all label assignments satisfying every equality and every fixed label. If no assignment exists, return None.

Input size limits:
- n is at most 1500.
- edges has at most 10000 entries.
- equalities has at most 500 entries.
- fixed has at most 10 entries and is consistent.
- weights are positive integers up to 10^9.
- A correct solution must handle the largest inputs in about one second.

Worked example:
minimum_linear_closure_under_xor_edges(
    4,
    [(0, 1, 4), (1, 2, 3), (2, 3, 5), (0, 3, 10)],
    [(0, 3)],
    [(0, 0), (2, 1)]
)
returns 8.
'''

ENTRY = "minimum_linear_closure_under_xor_edges"

def brute(n, edges, equalities, fixed):
    fixed_map = {}
    for v, b in fixed:
        if v in fixed_map and fixed_map[v] != b:
            return None
        fixed_map[v] = b

    best = None
    for bits in itertools.product([0, 1], repeat=n):
        ok = True
        for v, b in fixed_map.items():
            if bits[v] != b:
                ok = False
                break
        if not ok:
            continue
        for u, v in equalities:
            if bits[u] != bits[v]:
                ok = False
                break
        if not ok:
            continue
        cost = 0
        for u, v, w in edges:
            if bits[u] ^ bits[v]:
                cost += w
        if best is None or cost < best:
            best = cost
    return best

def gen_small(rng):
    cases = [
        (1, [], [], [(0, 0)]),
        (1, [], [], []),
        (2, [], [], [(0, 0), (1, 1)]),
        (2, [(0, 1, 7)], [], [(0, 0), (1, 1)]),
        (2, [(0, 1, 7)], [], [(0, 0), (1, 0)]),
        (2, [(0, 1, 7)], [(0, 1)], [(0, 0), (1, 0)]),
        (2, [(0, 0, 9)], [], [(0, 0)]),
        (3, [(0, 1, 5), (1, 2, 7)], [(0, 2)], [(0, 0), (2, 0)]),
        (3, [(0, 1, 5), (1, 2, 7)], [(0, 2)], [(0, 0), (2, 1)]),
        (3, [(0, 1, 5), (1, 2, 7)], [], [(0, 0), (2, 1)]),
        (4, [(0, 1, 4), (1, 2, 3), (2, 3, 5), (0, 3, 10)], [(0, 3)], [(0, 0), (2, 1)]),
        (4, [(0, 1, 1), (0, 1, 2)], [], [(0, 0), (1, 1)]),
        (4, [(0, 1, 1), (0, 1, 2)], [], [(0, 0), (1, 0)]),
        (5, [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 4, 1)], [], [(0, 0), (4, 1)]),
        (5, [(0, 4, 3), (1, 2, 4)], [(0, 4), (1, 2)], [(0, 1), (1, 0)]),
        (6, [(0, 5, 8), (1, 4, 6), (2, 3, 5)], [(0, 5), (1, 4), (2, 3)], [(0, 0), (1, 1), (2, 0)]),
        (6, [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 4, 1), (4, 5, 1), (5, 0, 1)], [], [(0, 0), (3, 1)]),
        (6, [(0, 2, 10), (2, 4, 10), (4, 0, 10)], [(0, 4)], [(0, 0), (2, 1)]),
        (6, [(0, 1, 100), (1, 2, 100), (2, 3, 100), (3, 4, 100), (4, 5, 100)], [(0, 5)], [(0, 0), (5, 0)]),
        (6, [(0, 1, 1), (0, 2, 2), (0, 3, 3), (0, 4, 4), (0, 5, 5)], [], [(0, 1), (5, 0)]),
    ]
    while len(cases) < 30:
        n = rng.randint(1, 6)
        edges = []
        for _ in range(rng.randint(0, 6)):
            u = rng.randint(0, n - 1)
            v = rng.randint(0, n - 1)
            w = rng.randint(1, 20)
            edges.append((u, v, w))
        equalities = []
        for _ in range(rng.randint(0, 3)):
            u = rng.randint(0, n - 1)
            v = rng.randint(0, n - 1)
            equalities.append((u, v))
        fixed = []
        for v in range(n):
            if rng.random() < 0.25:
                fixed.append((v, rng.randint(0, 1)))
        cases.append((n, edges, equalities, fixed))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 1500
        edges = []
        for _ in range(10000):
            u = rng.randrange(n)
            v = rng.randrange(n)
            w = rng.randint(1, 10 ** 6)
            edges.append((u, v, w))
        equalities = []
        for _ in range(500):
            u = rng.randrange(n)
            v = rng.randrange(n)
            equalities.append((u, v))
        fixed = [(0, 0), (1, 1)]
        cases.append((n, edges, equalities, fixed))
    return cases
