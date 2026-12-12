import itertools

SPEC = '''
weighted_colex_lexicographic_next_subset(n, weights, k, must_include, must_exclude, current)

You are given ground-set indices 0..n-1. Index i has nonnegative integer weight weights[i].
Consider exactly the k-element subsets S of indices that satisfy:
  - every index in must_include is in S;
  - no index in must_exclude is in S.
Inputs are valid: must_include and must_exclude are disjoint, len(must_include) <= k,
and at least k indices are available after excluding must_exclude. current is either None
or a valid k-subset.

Weighted colex order is defined as follows. Sort indices by (weight, index) ascending;
let rank(i) be the position of i in that sorted order. For a subset S, form the binary
string b_S of length n indexed by rank: b_S[rank(i)] = 1 iff i in S. Compare two
subsets by their binary strings from rank 0 upward; A is before B iff at the first
rank where they differ, A has 0 and B has 1.

Return the next valid k-subset after current in this order, as a list of indices in
ascending order. If current is None, return the first valid k-subset. If current is
already last, return None.

Limits: n <= 2000, k <= 1000, weights are nonnegative integers up to 10^9, and the
solution must handle the largest inputs in about one second.

Worked example:
weighted_colex_lexicographic_next_subset(4, [3, 1, 2, 1], 2, [], [], [0, 1]) == [1, 2]
'''

ENTRY = "weighted_colex_lexicographic_next_subset"

def brute(n, weights, k, must_include, must_exclude, current):
    must = set(must_include)
    exclude = set(must_exclude)
    allowed = [i for i in range(n) if i not in exclude]
    pool = [i for i in allowed if i not in must]
    need = k - len(must)
    if need < 0 or len(pool) < need:
        return None

    order = sorted(range(n), key=lambda i: (weights[i], i))
    rank = [0] * n
    for r, i in enumerate(order):
        rank[i] = r

    def key(S):
        b = [0] * n
        for i in S:
            b[rank[i]] = 1
        return tuple(b)

    subsets = []
    for combo in itertools.combinations(pool, need):
        subsets.append(tuple(sorted(list(must) + list(combo))))
    subsets.sort(key=key)

    if not subsets:
        return None
    if current is None:
        return list(subsets[0])

    cur = tuple(sorted(current))
    try:
        idx = subsets.index(cur)
    except ValueError:
        return None
    if idx + 1 >= len(subsets):
        return None
    return list(subsets[idx + 1])

def gen_small(rng):
    tuples = [
        (0, [], 0, [], [], None),
        (1, [7], 0, [], [], None),
        (1, [7], 1, [], [], None),
        (2, [5, 5], 1, [], [], None),
        (2, [5, 5], 1, [], [], [0]),
        (3, [1, 2, 3], 2, [0], [], [0, 1]),
        (3, [1, 2, 3], 2, [], [2], [0, 1]),
        (4, [1, 1, 1, 1], 2, [0, 1], [], [0, 1]),
        (4, [2, 1, 1, 2], 2, [0], [3], [0, 1]),
        (5, [3, 1, 2, 1, 2], 3, [1], [4], [1, 2, 3]),
        (5, [9, 9, 9, 9, 9], 5, [0, 1, 2, 3, 4], [], [0, 1, 2, 3, 4]),
        (6, [0, 0, 0, 0, 0, 0], 0, [], [], None),
    ]

    while len(tuples) < 25:
        n = rng.randint(0, 6)
        weights = [rng.randint(0, 3) for _ in range(n)]
        k = rng.randint(0, n)
        perm = list(range(n))
        rng.shuffle(perm)
        m = rng.randint(0, min(k, n))
        must = sorted(perm[:m])
        rest = perm[m:]
        max_e = len(rest) - (k - m)
        if max_e < 0:
            continue
        e = rng.randint(0, max_e)
        exclude = sorted(rest[:e])
        allowed = [i for i in range(n) if i not in set(exclude)]
        pool = [i for i in allowed if i not in set(must)]
        if len(pool) < k - m:
            continue
        if rng.random() < 0.2:
            current = None
        else:
            current = sorted(list(must) + rng.sample(pool, k - m))
        tuples.append((n, weights, k, must, exclude, current))

    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 2000
        weights = [rng.randint(0, 50) for _ in range(n)]
        k = 1000
        perm = list(range(n))
        rng.shuffle(perm)
        m = rng.randint(0, min(k, n // 2))
        must = sorted(perm[:m])
        rest = perm[m:]
        max_e = len(rest) - (k - m)
        e = rng.randint(0, max_e)
        exclude = sorted(rest[:e])
        allowed = [i for i in range(n) if i not in set(exclude)]
        pool = [i for i in allowed if i not in set(must)]
        current = sorted(list(must) + pool[:k - m])
        tuples.append((n, weights, k, must, exclude, current))
    return tuples
