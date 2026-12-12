SPEC = r'''
knapsack_floor_budget_xor_subset_count(items, budget, thresholds, forbidden)

Count subsets of distinct item indices, including the empty subset, that satisfy:
- sum(subset) <= budget,
- sum(subset) >= threshold for each requested threshold,
- xor(subset) is in forbidden.

The xor of the empty subset is 0. Return a list of integers, one per threshold, in the same order as thresholds.

Input limits:
- 0 <= len(items) <= 2000
- 0 <= budget <= 64
- 0 <= item value <= 63
- 0 <= threshold <= budget for each threshold; len(thresholds) <= 8
- 0 <= forbidden xor value <= 63; len(forbidden) <= 16

The solution must handle the largest sizes in about a second.

Worked example:
items = [1, 2, 3]
budget = 6
thresholds = [3, 6]
forbidden = [0]
Return [1, 1].
The only qualifying subset is {1, 2, 3}: sum = 6, xor = 1 ^ 2 ^ 3 = 0.
'''

ENTRY = "knapsack_floor_budget_xor_subset_count"

def brute(items, budget, thresholds, forbidden):
    forbidden_set = set(forbidden)
    counts = [0 for _ in thresholds]
    n = len(items)
    for mask in range(1 << n):
        total = 0
        x = 0
        for i in range(n):
            if (mask >> i) & 1:
                v = items[i]
                total += v
                x ^= v
        if total <= budget:
            for j, t in enumerate(thresholds):
                if total >= t and x in forbidden_set:
                    counts[j] += 1
    return counts

def gen_small(rng):
    cases = [
        ([], 0, [0], [0]),
        ([], 5, [0, 3], [0, 1]),
        ([0], 0, [0], [0]),
        ([0], 10, [0], [1]),
        ([5], 5, [5], [5]),
        ([5], 4, [5], [5]),
        ([3, 5], 8, [8], [6]),
        ([3, 5], 8, [8], [7]),
        ([1, 2, 3], 6, [3], [0]),
        ([1, 2, 3], 6, [6], [0]),
        ([1, 2, 3], 6, [0], [0]),
        ([1, 2, 3], 6, [0], []),
        ([7, 8, 9], 24, [24], [6]),
        ([7, 8, 9], 24, [24], [0]),
        ([0, 0, 0], 3, [0], [0]),
        ([1, 1, 1], 3, [3], [1]),
        ([2, 4, 6], 12, [6], [0]),
        ([2, 4, 6], 12, [12], [0]),
        ([4, 4, 4], 8, [8], [0]),
        ([1, 3, 5, 7], 16, [4], [4]),
        ([1, 3, 5, 7], 16, [16], [0]),
        ([9, 10, 11], 30, [30], [5]),
        ([9, 10, 11], 30, [0], [0, 1, 2]),
        ([5, 6], 11, [11, 0], [3]),
        ([5, 6], 11, [11, 0], [11]),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 6)
        items = [rng.randint(0, 7) for _ in range(n)]
        budget = rng.randint(0, 8)
        thresholds = [rng.randint(0, budget) for _ in range(rng.randint(1, 3))]
        forbidden = [rng.randint(0, 7) for _ in range(rng.randint(0, 3))]
        cases.append((items, budget, thresholds, forbidden))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        items = [rng.randint(0, 63) for _ in range(2000)]
        budget = 64
        thresholds = [0, 32, 64]
        forbidden = [0, 7, 63]
        cases.append((items, budget, thresholds, forbidden))
    return cases
