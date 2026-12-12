import itertools

SPEC = '''
lexicographic_rank_bucket_constrained_permutation(bucket_sizes, constraints, target)

Return the 0-based lexicographic rank of `target` among all valid permutations of labels 0..n-1, where n = sum(bucket_sizes).

Labels are assigned to buckets in order: bucket 0 gets labels 0..s0-1, bucket 1 gets labels s0..s0+s1-1, and so on. A permutation is bucket-blocked when every bucket appears as one consecutive block in bucket order, with arbitrary order inside each bucket. A permutation is valid when it is bucket-blocked and satisfies every constraint (u, v), meaning u must appear before v.

`target` must be a permutation of labels 0..n-1. If `target` is not a permutation, if a constraint is malformed or references an out-of-range label, or if `target` violates the constraints, return -1. Otherwise return the index of `target` in the lexicographically sorted list of all valid permutations.

Limits: n <= 200, number of buckets <= 3, constraints <= 1000. A correct solution must handle the largest allowed inputs in about a second.

Worked example:
bucket_sizes = [2, 1]
constraints = []
target = [1, 0, 2]
Valid permutations are [0, 1, 2] and [1, 0, 2]. Lexicographically, [1, 0, 2] is rank 1.
'''

ENTRY = "lexicographic_rank_bucket_constrained_permutation"

def brute(bucket_sizes, constraints, target):
    try:
        sizes = [int(s) for s in bucket_sizes]
        target = list(target)
        cons = [tuple(c) for c in constraints]
    except Exception:
        return -1
    if any(s < 0 for s in sizes):
        return -1
    n = sum(sizes)
    if len(target) != n or sorted(target) != list(range(n)):
        return -1
    for c in cons:
        if len(c) != 2:
            return -1
        u, v = c
        if not isinstance(u, int) or not isinstance(v, int):
            return -1
        if u == v or u < 0 or v < 0 or u >= n or v >= n:
            return -1
    buckets = []
    start = 0
    for s in sizes:
        buckets.append(list(range(start, start + s)))
        start += s
    perms = [list(itertools.permutations(b)) for b in buckets]
    valid = []
    for combo in itertools.product(*perms):
        p = [x for b in combo for x in b]
        pos = [0] * n
        for i, x in enumerate(p):
            pos[x] = i
        ok = True
        for u, v in cons:
            if pos[u] >= pos[v]:
                ok = False
                break
        if ok:
            valid.append(p)
    try:
        return valid.index(target)
    except ValueError:
        return -1

def gen_small(rng):
    cases = [
        ([], [], []),
        ([0], [], []),
        ([1], [], [0]),
        ([2], [], [0, 1]),
        ([2], [], [1, 0]),
        ([2], [(0, 1)], [0, 1]),
        ([2], [(0, 1)], [1, 0]),
        ([2], [(1, 0)], [0, 1]),
        ([2], [(1, 0)], [1, 0]),
        ([2, 2], [], [0, 1, 2, 3]),
        ([2, 2], [], [1, 0, 3, 2]),
        ([2, 2], [(0, 3)], [0, 1, 2, 3]),
        ([2, 2], [(3, 0)], [0, 1, 2, 3]),
        ([3], [(0, 2)], [1, 0, 2]),
        ([3], [(0, 2)], [2, 0, 1]),
        ([3], [(0, 2)], [0, 1, 2]),
        ([3], [(0, 2)], [1, 0, 2]),
        ([3], [(0, 2)], [0, 2, 1]),
        ([3], [(0, 2)], [2, 1, 0]),
        ([2, 1, 2], [(0, 4)], [0, 1, 2, 3, 4]),
        ([2, 1, 2], [(4, 0)], [0, 1, 2, 3, 4]),
        ([2, 1, 2], [(0, 4)], [1, 0, 2, 3, 4]),
        ([4], [], [3, 2, 1, 0]),
        ([4], [(0, 3)], [0, 1, 2, 3]),
        ([4], [(0, 3)], [1, 0, 2, 3]),
        ([4], [(0, 3)], [3, 0, 1, 2]),
    ]
    for _ in range(40):
        m = rng.randint(1, 3)
        sizes = [rng.randint(0, 3) for _ in range(m)]
        n = sum(sizes)
        if n > 5:
            continue
        cons = []
        for _ in range(rng.randint(0, 3)):
            u = rng.randint(0, n - 1)
            v = rng.randint(0, n - 1)
            if u != v:
                cons.append((u, v))
        p = list(range(n))
        rng.shuffle(p)
        cases.append((sizes, cons, p))
    return cases

def gen_large(rng):
    cases = []
    cases.append(([100, 100], [], list(range(99, -1, -1)) + list(range(199, 99, -1))))
    sizes = [80, 60, 60]
    target = list(range(79, -1, -1)) + list(range(80, 140)) + list(range(199, 139, -1))
    cons = [(79, 0), (199, 140), (0, 199)]
    cases.append((sizes, cons, target))
    sizes = [1, 198, 1]
    target = [0] + list(range(198, 0, -1)) + [199]
    cons = [(198, 1), (0, 199)]
    cases.append((sizes, cons, target))
    return cases
