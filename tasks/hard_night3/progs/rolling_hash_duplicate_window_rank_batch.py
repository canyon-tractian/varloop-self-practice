import random

SPEC = '''
rolling_hash_duplicate_window_rank_batch(a, k, threshold)

Given a list a of integers, a window size k, and a threshold, consider every fixed window a[i:i+k] for 0 <= i <= len(a)-k.

Define the rolling hash of a window as follows:
h = 0
for t in 0, ..., k-1:
    h = (h * 131 + a[i+t]) mod 2^64

Define the value-frequency rank of a window as the maximum frequency of any single value inside that window, i.e. max_v count(v in window).

Return a sorted list of 0-based start indices i such that:
1. the rolling hash of a[i:i+k] is equal to the rolling hash of at least one other window a[j:j+k], j != i; and
2. the value-frequency rank of a[i:i+k] is strictly below threshold.

If there are no such windows, return [].

Limits: 0 <= len(a) <= 300000, 1 <= k <= 200, 1 <= threshold <= k+1, and values are integers in [-10^9, 10^9]. The solution must handle the largest sizes in about one second.

Worked example:
a = [1, 1, 2, 1, 1], k = 2, threshold = 3
Windows:
i=0: [1, 1], counts {1: 2}, rank 2
i=1: [1, 2], counts {1: 1, 2: 1}, rank 1
i=2: [2, 1], counts {2: 1, 1: 1}, rank 1
i=3: [1, 1], counts {1: 2}, rank 2
The hash of i=0 equals the hash of i=3, and both have rank 2 < 3. Therefore the return value is [0, 3].
'''

ENTRY = "rolling_hash_duplicate_window_rank_batch"

def brute(a, k, threshold):
    n = len(a)
    if k < 1 or n < k:
        return []
    MOD = 1 << 64
    hashes = []
    ranks = []
    for i in range(0, n - k + 1):
        h = 0
        counts = {}
        for t in range(k):
            v = a[i + t]
            h = (h * 131 + v) % MOD
            counts[v] = counts.get(v, 0) + 1
        hashes.append(h)
        ranks.append(max(counts.values()))
    seen = {}
    for h in hashes:
        seen[h] = seen.get(h, 0) + 1
    return [i for i, h in enumerate(hashes) if seen[h] > 1 and ranks[i] < threshold]

def gen_small(rng):
    cases = [
        ([], 1, 2),
        ([1], 1, 2),
        ([1], 2, 2),
        ([1, 2], 2, 2),
        ([1, 1], 2, 2),
        ([1, 1, 2, 1, 1], 2, 3),
        ([5, 5, 7, 5, 5], 2, 2),
        ([1, 2, 1, 2], 2, 2),
        ([3, 3, 3, 3], 2, 4),
        ([3, 3, 3, 3], 2, 2),
        ([1, 2, 3, 4, 1, 2, 3, 4], 4, 3),
        ([9] * 5, 3, 4),
        ([9] * 5, 3, 3),
        ([1, 2, 1, 2, 1, 2], 3, 2),
        ([1, 2, 1, 2, 1, 2], 3, 3),
        ([7, 7, 8, 8], 2, 2),
        ([7, 7, 8, 8, 7, 7], 2, 2),
        ([7, 7, 8, 8, 7, 7], 2, 3),
        ([1, 2, 3, 4, 5, 6], 6, 2),
        ([1, 1, 2, 2, 3, 3], 2, 2),
        ([1, 1, 2, 2, 1, 1], 2, 3),
        ([5, 5, 5, 6, 5, 5], 3, 3),
        ([5, 5, 6, 5, 5, 6], 3, 3),
        ([2, 2, 2, 2, 2], 5, 6),
        ([2, 2, 2, 2, 2], 5, 5),
    ]
    for _ in range(10):
        n = rng.randint(0, 12)
        k = rng.randint(1, 4)
        threshold = rng.randint(1, k + 1)
        a = [rng.randint(-3, 5) for _ in range(n)]
        cases.append((a, k, threshold))
    return cases

def gen_large(rng):
    pattern = [1, 2, 3, 4] * 75000
    constant = [7] * 300000
    return [
        (pattern, 200, 51),
        (pattern, 200, 50),
        (constant, 200, 201),
    ]
