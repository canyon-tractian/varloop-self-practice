import random

SPEC = '''
sliding_window_weighted_median_batch(a, weights, k)

Given a list a of n integers, a list weights of n positive integers, and an integer k with 1 <= k <= n, compute the weighted median of every contiguous window a[i:i+k] for i = 0, 1, ..., n-k.

Weighted median definition: sort the window's values ascending, keep their weights attached, and return the smallest value v such that the sum of weights of all values <= v is at least half of the window's total weight. If the total weight is even, this is the lower weighted median.

Return a list of length n-k+1, one weighted median per window, in left-to-right order.

Input size limits: n up to 200000, 1 <= k <= n, weights up to 10^9, values between -10^9 and 10^9. A correct solution must handle the largest sizes in about a second.

Worked example:
a = [5, 1, 4, 2]
weights = [2, 1, 1, 2]
k = 3

Window 0 values [5, 1, 4] with weights [2, 1, 1], total weight 4, half weight 2. Sorted values: 1 weight 1, 4 weight 1, 5 weight 2. Cumulative weight reaches 2 at value 4, so the median is 4.

Window 1 values [1, 4, 2] with weights [1, 1, 2], total weight 4, half weight 2. Sorted values: 1 weight 1, 2 weight 2, 4 weight 1. Cumulative weight reaches 2 at value 2, so the median is 2.

Return [4, 2].
'''

ENTRY = "sliding_window_weighted_median_batch"


def brute(a, weights, k):
    n = len(a)
    if k < 1 or k > n:
        raise ValueError("k must satisfy 1 <= k <= len(a)")
    if len(weights) != n:
        raise ValueError("weights must have the same length as a")
    out = []
    for i in range(0, n - k + 1):
        items = list(zip(a[i:i + k], weights[i:i + k]))
        total = sum(w for _, w in items)
        half = total / 2
        items.sort(key=lambda item: item[0])
        cum = 0
        median = None
        for value, weight in items:
            cum += weight
            if cum >= half:
                median = value
                break
        out.append(median)
    return out


def gen_small(rng):
    tuples = [
        ([7], [3], 1),
        ([1, 2], [1, 1], 1),
        ([1, 2], [1, 1], 2),
        ([1, 1, 1], [1, 1, 1], 2),
        ([2, 2, 2], [5, 5, 5], 3),
        ([-10**9, 10**9], [1, 1], 2),
        ([5, 1, 4, 2], [2, 1, 1, 2], 3),
        ([3, 3, 1, 1], [1, 1, 1, 1], 2),
        ([4, 4, 4, 1], [1, 1, 1, 100], 3),
        ([1, 2, 3, 4, 5], [1, 2, 3, 4, 5], 3),
        ([9, 8, 7], [2, 2, 2], 2),
        ([0, 0, 0, 0], [1, 2, 3, 4], 4),
    ]
    while len(tuples) < 30:
        n = rng.randint(1, 8)
        k = rng.randint(1, n)
        a = [rng.randint(-5, 5) for _ in range(n)]
        weights = [rng.randint(1, 5) for _ in range(n)]
        tuples.append((a, weights, k))
    return tuples


def gen_large(rng):
    tuples = []
    for k in (5000, 10000, 20000):
        n = 200000
        a = [rng.randint(-10**9, 10**9) for _ in range(n)]
        weights = [rng.randint(1, 10**9) for _ in range(n)]
        tuples.append((a, weights, k))
    return tuples
