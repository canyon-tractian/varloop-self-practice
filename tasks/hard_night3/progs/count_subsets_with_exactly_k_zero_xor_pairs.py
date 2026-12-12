import random
from collections import Counter

SPEC = '''count_subsets_with_exactly_k_zero_xor_pairs(labels, k)

You are given a list `labels` of n nonnegative integers, one xor label per labeled item. A pair of distinct items is a zero-xor pair when their labels are equal, since equal labels xor to 0.

A subset may contain many disjoint zero-xor pairs: if s items with a given label value are chosen, they can form floor(s / 2) disjoint pairs. The number of disjoint zero-xor pairs in a subset is the sum over all label values of floor(s_label / 2).

Return the number of subsets of the n labeled items whose number of disjoint zero-xor pairs equals exactly k.

Rules:
- `labels` has length n, with 0 <= n <= 5000.
- `k` satisfies 0 <= k <= n // 2.
- Labels are nonnegative integers less than 2**31.
- Items are distinct and labeled by their positions.
- Count subsets, not ways to pair items.
- Return a Python int.

Input size limits: n up to 5000 and k up to n // 2. A solution must handle the largest cases in about a second.

Worked example:
labels = [1, 1, 2, 3, 3], k = 1
The label counts are 2 for label 1, 1 for label 2, and 2 for label 3. The number of subsets whose disjoint zero-xor pair count is exactly 1 is 12.
'''

ENTRY = "count_subsets_with_exactly_k_zero_xor_pairs"

def brute(labels, k):
    n = len(labels)
    total = 0
    for mask in range(1 << n):
        counts = {}
        for i in range(n):
            if (mask >> i) & 1:
                counts[labels[i]] = counts.get(labels[i], 0) + 1
        pairs = sum(v // 2 for v in counts.values())
        if pairs == k:
            total += 1
    return total

def gen_small(rng):
    cases = [
        ([], 0),
        ([5], 0),
        ([1, 1], 0),
        ([1, 1], 1),
        ([1, 2, 3], 0),
        ([1, 1, 2, 2], 0),
        ([1, 1, 2, 2], 1),
        ([1, 1, 2, 2], 2),
        ([7, 7, 7, 7], 1),
        ([7, 7, 7, 7], 2),
        ([0, 0, 0, 0, 0], 2),
        ([1, 1, 1, 2, 2, 2], 1),
        ([1, 1, 1, 2, 2, 2], 2),
        ([1, 1, 1, 1, 2], 2),
        ([1, 2, 3, 4, 5, 6], 0),
        ([9, 9, 9, 9, 9, 9], 3),
        ([3, 3, 4, 4, 5, 5, 6, 6], 4),
        ([1, 1, 2, 2, 3, 3, 4, 4], 2),
        ([5, 5, 5, 5, 5, 5, 5, 5, 5, 5], 5),
        ([1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], 6),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 7)
        labels = [rng.randint(0, 3) for _ in range(n)]
        max_k = sum(c // 2 for c in Counter(labels).values())
        k = rng.randint(0, max_k)
        cases.append((labels, k))
    return cases

def gen_large(rng):
    labels1 = list(range(2500)) * 2
    k1 = 2500

    labels2 = [rng.randrange(1000) for _ in range(5000)]
    k2 = sum(c // 2 for c in Counter(labels2).values())

    labels3 = [123] * 5000
    k3 = 2500

    return [(labels1, k1), (labels2, k2), (labels3, k3)]
