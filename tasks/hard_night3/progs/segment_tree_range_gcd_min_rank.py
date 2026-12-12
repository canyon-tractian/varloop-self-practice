import math

SPEC = '''
segment_tree_range_gcd_min_rank(n, a, ops)

Maintain an array a of length n under point updates and answer range queries.

Arguments:
- n: nonnegative integer, length of a.
- a: list of n positive integers, 1 <= a[i] <= 10^9.
- ops: list of operations, at most 5000 operations.
  - ('U', i, x): set a[i] = x, where 0 <= i < n and 1 <= x <= 10^9.
  - ('Q', l, r, k): query indices i with l <= i <= r, 0 <= l <= r < n, and 1 <= k <= 10^9.

For a query ('Q', l, r, k):
- Let S be the list of indices i in [l, r] such that a[i] <= k, in increasing index order.
- If S is empty, return (0, 0).
- If any a[i] for i in S equals 1, return (len(S), -1).
- Otherwise, partition S into the minimum number of consecutive blocks in index order such that every block has gcd > 1. The gcd of a single element is that element. Return (len(S), minimum_number_of_blocks).

Return a list of answers, one per query operation, in query order.

Limits: n up to 200000, ops up to 5000, values and k up to 10^9. The solution must handle the largest inputs in about one second.

Worked example:
segment_tree_range_gcd_min_rank(3, [6, 10, 15], [('Q', 0, 2, 10), ('U', 1, 7), ('Q', 0, 2, 10)])
returns [(2, 1), (2, 2)].
Initially the qualifying elements are 6 and 10, whose gcd is 2, so one block is needed. After setting a[1] = 7, the qualifying elements are 6 and 7, whose gcd is 1, so two blocks are needed.
'''

ENTRY = "segment_tree_range_gcd_min_rank"

def brute(n, a, ops):
    arr = list(a)
    answers = []

    def gcd_values(values):
        g = 0
        for v in values:
            g = math.gcd(g, v)
        return g

    for op in ops:
        if op[0] == 'U':
            _, i, x = op
            arr[i] = x
            continue

        _, l, r, k = op
        idx = [i for i in range(l, r + 1) if arr[i] <= k]
        if not idx:
            answers.append((0, 0))
            continue
        if any(arr[i] == 1 for i in idx):
            answers.append((len(idx), -1))
            continue

        vals = [arr[i] for i in idx]
        m = len(vals)
        dp = [None] * m
        dp[0] = 1
        for j in range(1, m):
            best = None
            for s in range(j + 1):
                if gcd_values(vals[s:j + 1]) > 1:
                    if s == 0:
                        cand = 1
                    else:
                        if dp[s - 1] is None:
                            continue
                        cand = dp[s - 1] + 1
                    if best is None or cand < best:
                        best = cand
            dp[j] = best
        answers.append((m, dp[m - 1]))

    return answers

def gen_small(rng):
    tuples = [
        (0, [], []),
        (1, [1], [('Q', 0, 0, 10)]),
        (1, [5], [('Q', 0, 0, 5)]),
        (2, [2, 4], [('Q', 0, 1, 10)]),
        (2, [2, 3], [('Q', 0, 1, 10)]),
        (3, [6, 10, 15], [('Q', 0, 2, 10)]),
        (3, [6, 7, 15], [('Q', 0, 2, 10)]),
        (3, [6, 7, 15], [('Q', 0, 2, 10), ('U', 1, 9), ('Q', 0, 2, 10)]),
        (4, [2, 4, 8, 16], [('Q', 0, 3, 100)]),
        (4, [2, 3, 4, 5], [('Q', 0, 3, 100)]),
        (5, [6, 10, 15, 21, 35], [('Q', 0, 4, 100)]),
        (4, [1, 2, 3, 4], [('Q', 0, 3, 10)]),
        (3, [10**9, 10**9, 1], [('Q', 0, 2, 10**9)]),
        (2, [7, 7], [('Q', 0, 1, 7)]),
        (2, [7, 8], [('Q', 0, 1, 7)]),
    ]

    while len(tuples) < 30:
        n = rng.randint(0, 5)
        a = [rng.randint(1, 5) for _ in range(n)]
        ops = []
        for _ in range(rng.randint(0, 4)):
            if n == 0:
                break
            if rng.random() < 0.4:
                ops.append(('U', rng.randint(0, n - 1), rng.randint(1, 5)))
            else:
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                k = rng.randint(1, 5)
                ops.append(('Q', l, r, k))
        tuples.append((n, a, ops))

    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 200000
        a = [rng.randint(2, 10**9) for _ in range(n)]
        ops = []
        for _ in range(5000):
            if rng.random() < 0.3:
                ops.append(('U', rng.randint(0, n - 1), rng.randint(2, 10**9)))
            else:
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                k = rng.randint(2, 10**9)
                ops.append(('Q', l, r, k))
        tuples.append((n, a, ops))
    return tuples
