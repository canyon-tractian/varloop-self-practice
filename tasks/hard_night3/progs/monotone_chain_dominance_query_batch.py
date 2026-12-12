import random

SPEC = '''
monotone_chain_dominance_query_batch(chains, queries)

A lattice point is a tuple (x, y) of integers. A chain is a list of lattice points whose x-coordinates are strictly increasing and whose y-coordinates are nondecreasing.

A chain dominates a query point q = (qx, qy) if there exists a point p = (px, py) on the chain such that px >= qx and py >= qy.

For each query, in input order, return the 0-based index of the first chain that dominates it; return -1 if no chain dominates it.

Return value: a list of integers, one per query.

Input limits: 1 <= len(chains) <= 50; total number of points across all chains <= 40000; 1 <= len(queries) <= 40000; coordinates are integers in [-1000000000, 1000000000]. The solution must handle the largest sizes in about one second.

Worked example:
chains = [[(1, 1), (2, 2)], [(3, 3)]]
queries = [(2, 2), (2, 3), (4, 4), (0, 0)]
returns [0, 1, -1, 0]
'''

ENTRY = "monotone_chain_dominance_query_batch"


def brute(chains, queries):
    answers = []
    for q in queries:
        qx, qy = q
        found = -1
        for i, chain in enumerate(chains):
            ok = False
            for p in chain:
                px, py = p
                if px >= qx and py >= qy:
                    ok = True
                    break
            if ok:
                found = i
                break
        answers.append(found)
    return answers


def _rand_small_chain(rng, max_len=4):
    n = rng.randint(1, max_len)
    x = rng.randint(-3, 3)
    y = rng.randint(-3, 3)
    pts = []
    for _ in range(n):
        x += rng.randint(1, 3)
        y += rng.randint(0, 3)
        pts.append((x, y))
    return pts


def gen_small(rng):
    cases = [
        ([], []),
        ([], [(0, 0), (5, 5)]),
        ([[(0, 0)]], []),
        ([[(0, 0)]], [(0, 0)]),
        ([[(0, 0)]], [(1, 1)]),
        ([[(0, 0)]], [(-1, -1)]),
        ([[(1, 2), (2, 2)]], [(2, 2)]),
        ([[(1, 2), (2, 2)]], [(2, 3)]),
        ([[(1, 1), (2, 2), (3, 3)]], [(2, 2), (2, 3), (4, 4), (0, 0)]),
        ([[(1, 1), (2, 2)], [(1, 3), (2, 4)]], [(2, 2), (2, 4), (2, 5)]),
        ([[(5, 5)]], [(5, 5), (4, 5), (5, 4), (6, 6)]),
        ([[(0, 0), (10, 10)]], [(5, 5), (5, 6), (11, 11)]),
        ([[(0, 0), (1, 0), (2, 0)]], [(1, 0), (1, 1), (3, 0)]),
        ([[(0, 0), (2, 2), (4, 4)], [(1, 1), (3, 3)]], [(2, 2), (2, 3), (4, 5)]),
    ]
    for _ in range(16):
        chains = [_rand_small_chain(rng, 4) for _ in range(rng.randint(1, 3))]
        queries = [(rng.randint(-5, 8), rng.randint(-5, 8)) for _ in range(rng.randint(1, 5))]
        cases.append((chains, queries))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        chains = []
        for _ in range(40):
            pts = []
            y = 0
            for x in range(1000):
                y += rng.randint(0, 3)
                pts.append((x, y))
            chains.append(pts)
        queries = [(rng.randint(-50, 1050), rng.randint(-50, 2500)) for _ in range(40000)]
        cases.append((chains, queries))
    return cases
