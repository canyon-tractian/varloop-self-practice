import itertools

SPEC = '''
weighted_interval_layer_cover_budget(n, L, b, K, w)

You are given n items on a line, indexed 0 through n-1. Candidate intervals are all pairs [i, j] with 0 <= i <= j < n. Each candidate interval has a nonnegative integer weight w[i][j]; only the upper triangle of w is used.

Choose a set of candidate intervals, each at most once. Every chosen interval [i, j] increases the coverage count of every item p with i <= p <= j by 1.

Requirements:
- The coverage count of every item p must be at least L.
- The coverage count of every item p must be at most b[p].
- At most K intervals may be chosen.
- Minimize the sum of the weights of the chosen intervals.

Return the minimum total weight as an integer. Return -1 if no choice satisfies all requirements.

Input size limits:
- 0 <= n <= 250
- 1 <= L <= 4
- 0 <= b[p] <= 6 for every p
- 0 <= K <= 100
- 0 <= w[i][j] <= 10^9 for i <= j
- The solution must handle the largest sizes in about one second.

Worked example:
weighted_interval_layer_cover_budget(3, 1, [1, 1, 1], 2,
    [[5, 3, 10],
     [0, 1, 3],
     [0, 0, 5]])
returns 8, for example by choosing intervals [0, 1] with weight 3 and [2, 2] with weight 5.
'''

ENTRY = "weighted_interval_layer_cover_budget"


def brute(n, L, b, K, w):
    intervals = [(i, j, w[i][j]) for i in range(n) for j in range(i, n)]
    best = None
    max_size = min(K, len(intervals))
    for size in range(0, max_size + 1):
        for combo in itertools.combinations(intervals, size):
            cov = [0] * n
            cost = 0
            for i, j, wt in combo:
                for p in range(i, j + 1):
                    cov[p] += 1
                cost += wt
            if all(L <= cov[p] <= b[p] for p in range(n)):
                if best is None or cost < best:
                    best = cost
    return -1 if best is None else best


def gen_small(rng):
    tuples = [
        (0, 1, [], 0, []),
        (1, 1, [1], 1, [[5]]),
        (1, 2, [2], 1, [[7]]),
        (1, 1, [0], 0, [[3]]),
        (2, 1, [1, 1], 1, [[1, 2], [0, 4]]),
        (2, 1, [1, 1], 2, [[3, 6], [0, 3]]),
        (2, 1, [1, 1], 1, [[0, 0], [0, 0]]),
        (3, 1, [1, 1, 1], 2, [[4, 1, 9], [0, 2, 1], [0, 0, 4]]),
        (3, 1, [2, 2, 2], 3, [[8, 2, 7], [0, 3, 2], [0, 0, 8]]),
        (4, 1, [1, 1, 1, 1], 4, [[9, 1, 8, 7], [0, 9, 1, 8], [0, 0, 9, 1], [0, 0, 0, 9]]),
    ]
    for _ in range(22):
        n = rng.randint(1, 4)
        L = rng.randint(1, 2)
        b = [rng.randint(L, L + 1) for _ in range(n)]
        K = rng.randint(0, 3)
        w = [[0] * n for _ in range(n)]
        for i in range(n):
            for j in range(i, n):
                w[i][j] = rng.randint(0, 9)
        tuples.append((n, L, b, K, w))
    return tuples


def gen_large(rng):
    out = []
    for _ in range(3):
        n = 250
        L = 4
        b = [rng.randint(L, L + 2) for _ in range(n)]
        K = 100
        w = [[0] * n for _ in range(n)]
        for i in range(n):
            for j in range(i, n):
                w[i][j] = rng.randint(0, 1000)
        out.append((n, L, b, K, w))
    return out
