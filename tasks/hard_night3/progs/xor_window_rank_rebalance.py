import random

SPEC = '''
xor_window_rank_rebalance(x, w, k)

x is a list of 0/1 values of length n. w is a positive integer window size. k is a positive integer rank threshold.

Consider every window starting at i = 0, 1, ..., n - w. If n < w, return [].

For window i:
- ones = sum(x[i:i + w])
- zeros = w - ones
- xor = ones mod 2
- minority = min(ones, zeros)

Let the rank of a minority value v among all windows be:
rank(v) = 1 + number of windows whose minority value is strictly less than v.
Ties receive the same rank.

Return a sorted list of the start indices i whose minority rank is at least k.
If k <= 1, return all window start indices. If k is greater than the number of windows, return [].

Input limits: 0 <= n <= 200000, 1 <= w <= 1000, 1 <= k <= n + 1.
The solution must handle the largest sizes in about a second.

Worked example:
x = [0, 1, 1, 0], w = 2, k = 2
Windows:
i = 0: bits [0, 1], ones = 1, minority = 1
i = 1: bits [1, 1], ones = 2, minority = 0
i = 2: bits [1, 0], ones = 1, minority = 1
Minority values: [1, 0, 1]
Ranks: value 0 has rank 1; value 1 has rank 2.
k = 2, so return [0, 2].
'''

ENTRY = "xor_window_rank_rebalance"


def brute(x, w, k):
    n = len(x)
    if n < w:
        return []
    count = n - w + 1
    mins = []
    for i in range(count):
        ones = sum(x[i:i + w])
        mins.append(min(ones, w - ones))
    ranks = []
    for m in mins:
        ranks.append(1 + sum(1 for m2 in mins if m2 < m))
    return [i for i, r in enumerate(ranks) if r >= k]


def gen_small(rng):
    cases = [
        ([], 1, 1),
        ([0], 1, 1),
        ([1], 1, 1),
        ([0, 1], 2, 1),
        ([0, 1], 2, 2),
        ([0, 1], 2, 3),
        ([0, 1], 3, 1),
        ([1, 1, 1], 2, 1),
        ([1, 1, 1], 2, 2),
        ([0, 1, 0, 1], 2, 2),
        ([0, 1, 0, 1], 2, 3),
        ([1, 0, 1, 0], 2, 2),
        ([0, 0, 1, 1], 2, 2),
        ([0, 1, 1, 0], 2, 2),
        ([1, 1, 0, 0], 2, 3),
        ([0, 1, 0, 1, 0], 3, 2),
        ([1, 0, 1, 0, 1], 3, 3),
        ([0, 0, 0, 1, 1, 1], 3, 2),
        ([1, 0, 0, 1, 0, 0], 3, 2),
        ([0, 1, 0, 1, 0, 1], 4, 1),
        ([1, 1, 0, 0, 1, 1], 4, 2),
        ([0, 1, 1, 0, 0, 1], 4, 3),
        ([1, 0, 1, 0, 1, 0], 4, 4),
        ([0, 0, 1, 1, 0, 0, 1, 1], 4, 2),
    ]
    for _ in range(12):
        n = rng.randint(0, 8)
        x = [rng.randint(0, 1) for _ in range(n)]
        w = rng.randint(1, 4)
        k = rng.randint(1, n + 1)
        cases.append((x, w, k))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 180000
        w = 800
        x = [rng.randint(0, 1) for _ in range(n)]
        count = n - w + 1
        k = rng.randint(1, count + 1)
        cases.append((x, w, k))
    return cases
