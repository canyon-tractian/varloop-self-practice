SPEC = '''
minimum_bottleneck_label_point_set(n, labels, queries)

Points are at positions 0, 1, ..., n-1. Point i has integer label labels[i].
A query is an inclusive 0-based interval [l, r] with 0 <= l <= r < n.

A valid bottleneck set S is a nonempty subset of point indices such that every
query interval contains at least one index from S. The bottleneck of S is
max(labels[i] for i in S).

Return the minimum possible bottleneck over all valid bottleneck sets.
If queries is empty, return 0.

Input size limits:
- 1 <= n <= 200000
- 0 <= len(queries) <= 200000
- 0 <= l <= r < n
- 1 <= labels[i] <= 1000000000
- All large tests must finish in about one second.

Worked example:
minimum_bottleneck_label_point_set(5, [5, 1, 4, 2, 3], [[0, 2], [2, 4]])
returns 2, using S = {1, 3}: point 1 hits [0, 2], point 3 hits [2, 4], and
max(labels[1], labels[3]) = max(1, 2) = 2.
'''

ENTRY = "minimum_bottleneck_label_point_set"

def brute(n, labels, queries):
    import itertools
    if not queries:
        return 0
    best = None
    for size in range(1, n + 1):
        for S in itertools.combinations(range(n), size):
            ok = True
            for l, r in queries:
                if not any(l <= i <= r for i in S):
                    ok = False
                    break
            if ok:
                value = max(labels[i] for i in S)
                if best is None or value < best:
                    best = value
        if best is not None:
            return best
    return best

def gen_small(rng):
    return [
        (1, [5], []),
        (1, [7], [[0, 0]]),
        (2, [3, 4], [[0, 1]]),
        (2, [3, 4], [[0, 0], [1, 1]]),
        (3, [2, 2, 2], [[0, 1], [1, 2]]),
        (3, [9, 1, 9], [[0, 1], [1, 2]]),
        (3, [9, 1, 9], [[0, 0], [2, 2]]),
        (4, [5, 1, 5, 1], [[0, 2], [1, 3]]),
        (4, [5, 1, 5, 1], [[0, 1], [2, 3]]),
        (4, [5, 1, 5, 1], [[0, 1], [2, 3], [0, 3]]),
        (5, [5, 1, 4, 2, 3], [[0, 2], [2, 4]]),
        (5, [1, 2, 3, 4, 5], [[0, 4]]),
        (5, [5, 4, 3, 2, 1], [[0, 4]]),
        (5, [3, 3, 3, 3, 3], [[0, 1], [2, 3], [4, 4]]),
        (6, [1, 6, 1, 6, 1, 6], [[0, 2], [3, 5]]),
        (6, [6, 1, 6, 1, 6, 1], [[0, 2], [3, 5]]),
        (6, [6, 6, 1, 6, 6, 6], [[0, 2], [3, 5]]),
        (6, [6, 6, 1, 6, 6, 6], [[0, 2], [3, 5], [0, 5]]),
        (7, [1, 2, 3, 4, 5, 6, 7], [[0, 6]]),
        (7, [7, 6, 5, 4, 3, 2, 1], [[0, 6]]),
        (7, [2, 2, 2, 2, 2, 2, 2], [[0, 2], [3, 5], [6, 6]]),
        (8, [1, 8, 1, 8, 1, 8, 1, 8], [[0, 3], [4, 7]]),
        (8, [8, 1, 8, 1, 8, 1, 8, 1], [[0, 3], [4, 7]]),
        (8, [8, 8, 1, 8, 8, 8, 1, 8], [[0, 3], [4, 7]]),
        (8, [8, 8, 8, 1, 8, 8, 8, 1], [[0, 3], [4, 7]]),
        (9, [5, 5, 5, 5, 5, 5, 5, 5, 5], [[0, 2], [3, 5], [6, 8]]),
        (9, [1, 5, 5, 5, 5, 5, 5, 5, 5], [[0, 2], [3, 5], [6, 8]]),
        (9, [5, 5, 5, 5, 5, 5, 5, 5, 1], [[0, 2], [3, 5], [6, 8]]),
        (9, [5, 5, 5, 5, 5, 5, 5, 1, 1], [[0, 2], [3, 5], [6, 8]]),
        (10, [1, 1, 1, 1, 1, 1, 1, 1, 1, 1], [[0, 9]]),
    ]

def gen_large(rng):
    tests = []
    for _ in range(3):
        n = 200000
        m = 200000
        labels = [rng.randint(1, 1000000000) for _ in range(n)]
        queries = []
        for _ in range(m):
            l = rng.randrange(n)
            r = rng.randrange(l, n)
            queries.append([l, r])
        tests.append((n, labels, queries))
    return tests
