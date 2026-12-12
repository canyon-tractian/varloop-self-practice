SPEC = '''
minimum_cost_k_fold_cover_of_circles_on_a_ring(N, arcs, k, forbidden_points, forbidden_arcs)

You are given a discrete ring of N positions, numbered 0 through N-1 cyclically. Each arc is a triple (l, r, w): it covers the cyclic inclusive interval from l through r. For an arc (l, r, w), its length is L = (r - l) % N + 1, and it covers position p iff (p - l) % N < L. Thus (l, l, w) covers only l, while (l, (l - 1) % N, w) covers all N positions.

k is a nonnegative integer coverage requirement. forbidden_points is a list of positions that must have coverage exactly 0. forbidden_arcs is a list of indices into arcs that may not be chosen. Every other position must be covered at least k times. Each allowed arc may be chosen at most once. Arc weights are nonnegative integers.

Return the minimum total weight of a chosen set of allowed arcs satisfying all constraints, or None if no such set exists. Do not return the chosen arcs.

Input size limits: 1 <= N <= 2000, 0 <= len(arcs) <= 300, 0 <= k <= 4, 0 <= w <= 1000, and forbidden lists are subsets of the valid positions/indices. A correct solution must handle the largest sizes in about one second.

Worked example:
N = 4
arcs = [(0, 1, 2), (1, 2, 3), (2, 3, 4), (3, 0, 5)]
k = 1
forbidden_points = []
forbidden_arcs = []
The arcs cover: (0,1)->{0,1}, (1,2)->{1,2}, (2,3)->{2,3}, (3,0)->{3,0}. Choosing the first and third arcs covers all positions 0,1,2,3 with total weight 2+4=6, which is minimal. Return 6.
'''

ENTRY = "minimum_cost_k_fold_cover_of_circles_on_a_ring"

def brute(N, arcs, k, forbidden_points, forbidden_arcs):
    forbidden_points = set(forbidden_points)
    forbidden_arcs = set(forbidden_arcs)
    allowed = [i for i in range(len(arcs)) if i not in forbidden_arcs]

    coverage = []
    for i in allowed:
        l, r, w = arcs[i]
        L = (r - l) % N + 1
        coverage.append(frozenset((l + j) % N for j in range(L)))

    best = None
    m = len(allowed)
    for mask in range(1 << m):
        counts = [0] * N
        weight = 0
        for j in range(m):
            if (mask >> j) & 1:
                i = allowed[j]
                l, r, w = arcs[i]
                weight += w
                for p in coverage[j]:
                    counts[p] += 1

        ok = True
        for p in forbidden_points:
            if counts[p] != 0:
                ok = False
                break
        if ok:
            for p in range(N):
                if p not in forbidden_points and counts[p] < k:
                    ok = False
                    break

        if ok and (best is None or weight < best):
            best = weight
    return best

def gen_small(rng):
    cases = [
        (1, [(0, 0, 5)], 1, [], []),
        (1, [], 1, [], []),
        (1, [(0, 0, 0)], 0, [], []),
        (3, [(0, 2, 10)], 1, [], []),
        (4, [(0, 1, 1), (2, 3, 1)], 1, [], []),
        (2, [(0, 0, 1)], 1, [], []),
        (2, [(0, 1, 1)], 1, [0], []),
        (2, [(0, 1, 1)], 1, [], [0]),
        (3, [(0, 2, 100)], 0, [], []),
        (2, [(0, 1, 5), (0, 1, 5)], 1, [], []),
        (5, [(1, 3, 7)], 1, [], []),
        (4, [(0, 1, 2), (1, 2, 3), (2, 3, 4), (3, 0, 5)], 1, [], []),
        (4, [(0, 1, 2), (1, 2, 3), (2, 3, 4), (3, 0, 5)], 1, [0], []),
        (4, [(0, 1, 2), (1, 2, 3), (2, 3, 4), (3, 0, 5)], 1, [], [0, 1, 2, 3]),
        (3, [(0, 1, 1), (1, 2, 1), (2, 0, 1)], 2, [], []),
        (3, [(0, 1, 1), (1, 2, 1), (2, 0, 1)], 3, [], []),
        (2, [(0, 1, 0)], 1, [], []),
        (2, [(0, 1, 0)], 2, [], []),
        (3, [(0, 2, 1)], 1, [0, 1, 2], []),
        (4, [(0, 3, 9)], 1, [0, 1, 2, 3], []),
        (4, [(0, 3, 9)], 1, [0, 1], []),
        (5, [(0, 0, 1), (1, 1, 1), (2, 2, 1), (3, 3, 1), (4, 4, 1)], 1, [], []),
        (5, [(0, 4, 1)], 1, [0, 1, 2, 3, 4], []),
        (6, [(0, 5, 1), (0, 2, 2), (3, 5, 2)], 1, [2, 3], []),
        (6, [(0, 5, 1), (0, 2, 2), (3, 5, 2)], 1, [2, 3], [0]),
    ]

    while len(cases) < 28:
        N = rng.randint(1, 6)
        m = rng.randint(0, 5)
        arcs = []
        for _ in range(m):
            l = rng.randint(0, N - 1)
            r = rng.randint(0, N - 1)
            w = rng.randint(0, 9)
            arcs.append((l, r, w))
        k = rng.randint(0, 2)
        forbidden_points = [p for p in range(N) if rng.random() < 0.25]
        forbidden_arcs = [i for i in range(m) if rng.random() < 0.2]
        cases.append((N, arcs, k, forbidden_points, forbidden_arcs))
    return cases

def gen_large(rng):
    cases = []
    for idx in range(3):
        N = 2000
        m = 300
        arcs = []
        for _ in range(m):
            l = rng.randint(0, N - 1)
            r = rng.randint(0, N - 1)
            w = rng.randint(0, 1000)
            arcs.append((l, r, w))
        k = [1, 2, 3][idx]
        forbidden_points = rng.sample(range(N), 40)
        forbidden_arcs = rng.sample(range(m), 30)
        cases.append((N, arcs, k, forbidden_points, forbidden_arcs))
    return cases
