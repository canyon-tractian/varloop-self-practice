import random

SPEC = '''
rolling_hash_xor_distinct_plus_budget(a, k, m, t, target, budget)

Count windows of fixed length k in the integer list a.

For each window starting at i in [0, n-k], let r_j = a[i+j] % m for j in [0, k-1].
Define:
- distinct_count = number of distinct residues r_j in the window.
- xor_value = xor of the residues r_j.
- hash_value = rolling hash h = 0; for j in [0, k-1]: h = (h * 131 + r_j) % 1000003.

A window is qualifying iff distinct_count >= t and xor_value == target.
Group qualifying windows by hash_value. The number of duplicate hashes is sum(c - 1 for each hash group of size c).
If duplicate hashes <= budget, return the number of qualifying windows; otherwise return 0.

Limits: 0 <= n <= 150000, 1 <= k <= 80, 2 <= m <= 1000, 1 <= t <= k,
0 <= a[i] < 2^31, 0 <= target < 2^31, 0 <= budget <= 100000.
The solution must handle the largest sizes in about a second.

Worked example:
rolling_hash_xor_distinct_plus_budget([1, 2, 3, 4], 2, 5, 2, 1, 0) == 1
Only the window [2, 3] qualifies: residues [2, 3], distinct_count 2, xor 1, hash 265.
'''

ENTRY = "rolling_hash_xor_distinct_plus_budget"


def brute(a, k, m, t, target, budget):
    n = len(a)
    if k < 1 or m < 2 or n < k:
        return 0
    qualifying_hashes = []
    for i in range(0, n - k + 1):
        residues = [a[j] % m for j in range(i, i + k)]
        if len(set(residues)) < t:
            continue
        xor_value = 0
        for r in residues:
            xor_value ^= r
        if xor_value != target:
            continue
        h = 0
        for r in residues:
            h = (h * 131 + r) % 1000003
        qualifying_hashes.append(h)
    counts = {}
    for h in qualifying_hashes:
        counts[h] = counts.get(h, 0) + 1
    duplicates = sum(c - 1 for c in counts.values())
    if duplicates > budget:
        return 0
    return len(qualifying_hashes)


def gen_small(rng):
    return [
        ([], 1, 5, 1, 0, 0),
        ([9], 1, 10, 1, 9, 0),
        ([9], 1, 10, 1, 8, 0),
        ([1, 2], 2, 5, 2, 3, 0),
        ([1, 2], 2, 5, 2, 1, 0),
        ([1, 1, 2], 2, 5, 2, 3, 0),
        ([0, 0, 0, 0], 2, 3, 1, 0, 5),
        ([0, 0, 0, 0], 2, 3, 1, 0, 1),
        ([5, 5, 5], 2, 5, 1, 0, 10),
        ([1, 2, 3, 4, 5], 3, 4, 3, 0, 0),
        ([7, 8, 9, 10], 2, 3, 2, 1, 2),
        ([1, 2, 3, 4, 5, 6], 4, 7, 2, 5, 1),
        ([2, 4, 6, 8], 2, 4, 2, 6, 0),
        ([3, 3, 3, 3], 2, 3, 1, 0, 100),
        ([1, 2, 3, 4], 4, 5, 4, 0, 0),
        ([1, 2, 3, 4], 4, 5, 4, 1, 0),
        ([10, 20, 30], 2, 7, 2, 0, 0),
        ([1, 1, 1, 2], 2, 5, 2, 3, 0),
        ([4, 4, 4, 4, 4], 3, 2, 1, 0, 10),
        ([1, 2, 3, 4, 5, 6, 7], 3, 8, 3, 7, 2),
        ([9, 8, 7, 6, 5], 2, 9, 2, 1, 0),
        ([1, 2, 3, 4, 5, 6, 7, 8], 5, 6, 3, 10, 5),
        ([0] * 10, 4, 2, 1, 0, 1000),
        ([1] * 6, 3, 2, 1, 1, 0),
        ([2, 2, 2, 2], 2, 2, 1, 0, 0),
        ([1, 2, 1, 2, 1, 2], 2, 3, 2, 3, 1),
        ([5, 6, 7, 8, 9, 10], 3, 11, 3, 0, 0),
        ([3, 1, 4, 1, 5, 9], 4, 10, 3, 2, 1),
        ([8, 7, 6, 5, 4, 3, 2, 1], 4, 9, 4, 0, 0),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5, 10, 4, 5, 2),
    ]


def gen_large(rng):
    cases = []
    for _ in range(3):
        a = [rng.randint(0, 10 ** 9) for _ in range(150000)]
        cases.append((a, 80, 1000, 40, rng.randint(0, 255), rng.randint(0, 10000)))
    return cases
