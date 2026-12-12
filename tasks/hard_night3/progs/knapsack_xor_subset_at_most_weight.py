import itertools

SPEC = '''
knapsack_xor_subset_at_most_weight(values, weights, target, limit)

Count the subsets of the given items whose XOR of values equals target and whose sum of weights is at most limit.

Rules:
- values and weights are lists of the same length n.
- 0 <= n <= 32.
- Every value and target is a nonnegative integer less than 2^20.
- Every weight is a nonnegative integer at most 1000.
- limit is a nonnegative integer at most 10000.
- The empty subset is allowed and counts when target == 0 and limit >= 0.
- Return one integer: the number of valid subsets.
- The solution must handle the largest allowed sizes in about a second.

Worked example:
values = [1, 2, 3]
weights = [1, 2, 3]
target = 3
limit = 3
returns 2

The two subsets are {0, 1} (XOR 1 ^ 2 = 3, weight 1 + 2 = 3) and {2} (XOR 3, weight 3).
'''

ENTRY = "knapsack_xor_subset_at_most_weight"

def brute(values, weights, target, limit):
    n = len(values)
    total = 0
    for mask in range(1 << n):
        x = 0
        w = 0
        for i in range(n):
            if (mask >> i) & 1:
                x ^= values[i]
                w += weights[i]
        if x == target and w <= limit:
            total += 1
    return total

def gen_small(rng):
    cases = [
        ([], [], 0, 0),
        ([], [], 5, 10),
        ([0], [0], 0, 0),
        ([0], [5], 0, 0),
        ([5], [3], 5, 3),
        ([5], [3], 5, 2),
        ([5], [3], 0, 3),
        ([3, 3], [1, 1], 0, 2),
        ([3, 3], [1, 1], 0, 1),
        ([1, 2, 3], [1, 2, 3], 3, 3),
        ([1, 2, 3], [1, 2, 3], 0, 6),
        ([7, 8, 9, 10], [1, 2, 3, 4], 0, 10),
        ([15, 0, 15], [2, 0, 2], 0, 4),
        ([0, 0, 0], [0, 0, 0], 0, 0),
        ([1, 1, 1], [1, 1, 1], 1, 3),
        ([2, 4, 6, 8], [5, 5, 5, 5], 0, 20),
        ([9, 9, 9, 9], [1, 1, 1, 1], 0, 4),
        ([1, 2, 3, 4, 5], [1, 1, 1, 1, 1], 0, 5),
        ([1, 2, 3, 4, 5], [1, 1, 1, 1, 1], 0, 4),
        ([10, 20, 30], [7, 8, 9], 0, 24),
        ([10, 20, 30], [7, 8, 9], 0, 23),
        ([1, 2, 4, 8], [1, 1, 1, 1], 15, 4),
        ([1, 2, 4, 8], [1, 1, 1, 1], 15, 3),
        ([5, 5, 5], [2, 2, 2], 5, 6),
        ([5, 5, 5], [2, 2, 2], 0, 6),
    ]
    while len(cases) < 25:
        n = rng.randint(0, 6)
        values = [rng.randint(0, 15) for _ in range(n)]
        weights = [rng.randint(0, 5) for _ in range(n)]
        target = rng.randint(0, 15)
        limit = rng.randint(0, 20)
        cases.append((values, weights, target, limit))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 32
        values = [rng.randint(0, (1 << 20) - 1) for _ in range(n)]
        weights = [rng.randint(0, 1000) for _ in range(n)]
        target = rng.randint(0, (1 << 20) - 1)
        limit = rng.randint(0, 10000)
        cases.append((values, weights, target, limit))
    return cases
