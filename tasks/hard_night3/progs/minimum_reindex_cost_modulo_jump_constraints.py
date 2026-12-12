import itertools

SPEC = '''
minimum_reindex_cost_modulo_jump_constraints(n, residue, anchors)

We have n values 0, 1, ..., n-1 and n positions 0, 1, ..., n-1. A reindex is a permutation pi of the positions, where pi(i) is the new position of value i.

Rules:
- pi(i) must satisfy pi(i) == i (mod residue) for every i.
- For every anchor (i, j) in anchors, pi(i) must equal j.
- Anchors must have unique values and unique positions.
- Cost is sum_{i=0}^{n-1} abs(pi(i) - i).
- Return the minimum possible cost, or -1 if no valid permutation exists.

Input size limits:
- 0 <= n <= 200000
- 1 <= residue <= n
- 0 <= len(anchors) <= 2000
- All anchor coordinates are integers in [0, n).
- The solution must handle the largest sizes in about a second.

Worked example:
minimum_reindex_cost_modulo_jump_constraints(6, 2, [(0, 2), (3, 5)]) == 8
'''

ENTRY = "minimum_reindex_cost_modulo_jump_constraints"

def brute(n, residue, anchors):
    if not isinstance(n, int) or not isinstance(residue, int):
        return -1
    if n < 0 or residue <= 0:
        return -1

    seen_i = set()
    seen_j = set()
    for pair in anchors:
        if len(pair) != 2:
            return -1
        i, j = pair
        if not isinstance(i, int) or not isinstance(j, int):
            return -1
        if i < 0 or j < 0 or i >= n or j >= n:
            return -1
        if i in seen_i or j in seen_j:
            return -1
        if i % residue != j % residue:
            return -1
        seen_i.add(i)
        seen_j.add(j)

    best = None
    for perm in itertools.permutations(range(n)):
        ok = True
        for i, j in anchors:
            if perm[i] != j:
                ok = False
                break
        if not ok:
            continue
        cost = 0
        for i in range(n):
            cost += abs(perm[i] - i)
        if best is None or cost < best:
            best = cost
    return -1 if best is None else best

def gen_small(rng):
    return [
        (0, 1, []),
        (1, 1, []),
        (1, 1, [(0, 0)]),
        (2, 1, []),
        (2, 2, []),
        (2, 2, [(0, 1)]),
        (2, 2, [(0, 0), (1, 1)]),
        (3, 1, []),
        (3, 3, []),
        (3, 2, []),
        (3, 2, [(0, 2)]),
        (3, 2, [(0, 1)]),
        (4, 2, []),
        (4, 2, [(0, 2), (2, 0)]),
        (4, 2, [(0, 2), (1, 3)]),
        (4, 2, [(0, 2), (2, 0), (1, 3), (3, 1)]),
        (5, 2, []),
        (5, 2, [(0, 2), (2, 4), (4, 0)]),
        (5, 2, [(0, 2), (2, 0), (4, 2)]),
        (6, 2, [(0, 2), (3, 5)]),
        (6, 3, []),
        (6, 3, [(0, 3), (3, 0)]),
        (6, 3, [(0, 3), (1, 4), (2, 5)]),
        (7, 2, []),
        (7, 2, [(0, 2), (2, 4), (4, 6), (6, 0)]),
        (7, 3, [(0, 3), (3, 6), (6, 0)]),
        (5, 5, [(0, 0), (1, 1), (2, 2), (3, 3), (4, 4)]),
        (5, 5, [(0, 4)]),
        (6, 1, [(0, 5), (1, 4), (2, 3), (3, 2), (4, 1), (5, 0)]),
        (4, 4, [(0, 0), (1, 1), (2, 2), (3, 3)]),
    ]

def gen_large(rng):
    n = 200000

    vals = list(range(0, n, 2))
    poss = list(range(0, n, 2))
    rng.shuffle(vals)
    rng.shuffle(poss)
    anchors_even = list(zip(vals[:1000], poss[:1000]))

    anchors_thirds = []
    for cls in range(3):
        vals_cls = list(range(cls, n, 3))
        poss_cls = list(range(cls, n, 3))
        rng.shuffle(vals_cls)
        rng.shuffle(poss_cls)
        anchors_thirds.extend(list(zip(vals_cls[:333], poss_cls[:333])))

    vals_all = list(range(n))
    poss_all = list(range(n))
    rng.shuffle(vals_all)
    rng.shuffle(poss_all)
    anchors_all = list(zip(vals_all[:1000], poss_all[:1000]))

    return [
        (n, 2, anchors_even),
        (n, 3, anchors_thirds),
        (n, 1, anchors_all),
    ]
