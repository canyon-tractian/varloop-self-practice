import itertools
import random

SPEC = '''
sliding_window_median_under_arbitrary_deletes(a, k, queries)

Given a list `a` of n integers, a window size `k`, and a list of queries, answer one median per query.

For each query `(start, budget)`:
- The window is `a[start:start + k]`; `start` is always valid.
- An adversary may delete exactly `budget` elements from the window, where `0 <= budget < k`.
- The adversary chooses the deleted elements to make the median of the remaining elements as large as possible.
- Compute the median of the remaining `k - budget` elements: if the count is odd, return the middle element; if it is even, return the average of the two middle elements.
- Return a list of floats, one median per query, in query order.

Rules:
- `a` contains n integers.
- `1 <= k <= n`.
- `0 <= budget < k`.
- Queries are tuples `(start, budget)` with `0 <= start <= n - k`.
- Values are integers in the range `[-10^9, 10^9]`.
- The largest allowed input has `n <= 120000`, `k <= 81`, and at most `4000` queries.
- A solution must handle the largest inputs in about a second.

Worked example:
`a = [1, 2, 3, 4, 5]`, `k = 5`, `queries = [(0, 1)]`.
Deleting one element to maximize the median of the remaining four elements gives remaining `[2, 3, 4, 5]` or `[1, 3, 4, 5]`, whose median is `(3 + 4) / 2 = 3.5`.
Return `[3.5]`.
'''

ENTRY = "sliding_window_median_under_arbitrary_deletes"


def brute(a, k, queries):
    def median(vals):
        s = sorted(vals)
        m = len(s)
        if m % 2 == 1:
            return float(s[m // 2])
        return (s[m // 2 - 1] + s[m // 2]) / 2.0

    out = []
    for start, budget in queries:
        w = list(a[start:start + k])
        best = None
        for idxs in itertools.combinations(range(len(w)), budget):
            removed = set(idxs)
            rem = [w[i] for i in range(len(w)) if i not in removed]
            med = median(rem)
            if best is None or med > best:
                best = med
        out.append(best)
    return out


def gen_small(rng):
    cases = [
        ([], 1, []),
        ([7], 1, [(0, 0)]),
        ([1, 2], 2, []),
        ([1, 2, 3], 3, [(0, 0)]),
        ([1, 2, 3, 4], 4, [(0, 0)]),
        ([5, 5, 5], 3, [(0, 1)]),
        ([1, 2, 3, 4, 5], 5, [(0, 1)]),
        ([10, -10, 0], 3, [(0, 2)]),
        ([3, 1, 2], 3, [(0, 1)]),
        ([2, 2, 2, 2], 4, [(0, 2)]),
        ([1, 1, 1, 2, 2, 2], 6, [(0, 2)]),
        ([4, 1, 4, 1, 4], 5, [(0, 2)]),
    ]
    while len(cases) < 25:
        n = rng.randint(1, 7)
        k = rng.randint(1, n)
        a = [rng.randint(-5, 5) for _ in range(n)]
        q = []
        for _ in range(rng.randint(1, 3)):
            start = rng.randint(0, n - k)
            budget = rng.randint(0, k - 1)
            q.append((start, budget))
        cases.append((a, k, q))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 120000
        k = 81
        a = [rng.randint(-10**9, 10**9) for _ in range(n)]
        q = []
        for _ in range(4000):
            start = rng.randint(0, n - k)
            budget = rng.randint(0, k - 1)
            q.append((start, budget))
        cases.append((a, k, q))
    return cases
