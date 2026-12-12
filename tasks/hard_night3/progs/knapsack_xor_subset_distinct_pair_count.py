import random
import itertools

SPEC = '''
knapsack_xor_subset_distinct_pair_count(weights, values, capacity, r)

Given n items, item i has a positive integer weight weights[i] and a value values[i] in {0,1,2,3,4,5,6,7}.
Items are distinct by index. A subset is a set of item indices.

Return the number of subsets S such that:
1. sum(weights[i] for i in S) <= capacity;
2. XOR of values[i] for i in S equals 0, where the XOR of the empty set is 0;
3. the number of distinct values among items in S equals r, where the empty subset has distinct-value count 0.

Rules:
- weights and values have the same length n.
- 0 <= n <= 1500.
- 1 <= weights[i] <= 10.
- 0 <= capacity <= 1500.
- 0 <= r <= 4.
- values[i] are integers in {0,...,7}.
- The answer can be large; return a Python int.
- The solution must handle the largest allowed sizes in about one second.

Worked example:
weights = [1, 1, 1, 1]
values = [1, 1, 2, 2]
capacity = 4
r = 2

The only qualifying subset is {0, 1, 2, 3}: its weight is 4, its XOR is 1 ^ 1 ^ 2 ^ 2 = 0, and it has two distinct values, {1, 2}.
Return 1.
'''

ENTRY = "knapsack_xor_subset_distinct_pair_count"

def brute(weights, values, capacity, r):
    n = len(weights)
    total = 0
    for size in range(n + 1):
        for idxs in itertools.combinations(range(n), size):
            if sum(weights[i] for i in idxs) > capacity:
                continue
            x = 0
            for i in idxs:
                x ^= values[i]
            if x != 0:
                continue
            if len(set(values[i] for i in idxs)) != r:
                continue
            total += 1
    return total

def gen_small(rng):
    return [
        ([], [], 0, 0),
        ([], [], 5, 0),
        ([], [], 5, 1),
        ([1], [0], 0, 0),
        ([1], [0], 1, 0),
        ([1], [0], 1, 1),
        ([1], [3], 1, 1),
        ([2], [0], 1, 0),
        ([1, 1], [1, 1], 2, 1),
        ([1, 1], [1, 1], 1, 1),
        ([1, 1], [1, 2], 2, 2),
        ([1, 1, 1, 1], [1, 1, 2, 2], 4, 2),
        ([1, 1, 1, 1], [1, 1, 2, 2], 3, 2),
        ([1, 1, 1, 1], [1, 1, 2, 2], 4, 1),
        ([1, 1, 1, 1], [1, 1, 2, 2], 4, 0),
        ([1, 1, 1, 1], [1, 1, 2, 2], 4, 3),
        ([1, 2, 3], [1, 2, 3], 4, 2),
        ([1, 2, 3], [1, 2, 3], 6, 2),
        ([1, 1, 2], [0, 0, 0], 3, 1),
        ([1, 1, 1], [7, 7, 7], 3, 1),
        ([1, 1, 1, 1], [7, 7, 7, 7], 4, 1),
        ([1, 1, 1, 1], [7, 7, 7, 7], 3, 1),
        ([1, 2, 3, 4], [0, 1, 2, 3], 10, 4),
        ([1, 1, 1, 1, 1], [1, 2, 3, 4, 5], 10, 5),
        ([5], [0], 5, 1),
        ([5], [0], 4, 1),
        ([1, 1], [3, 3], 2, 1),
        ([1, 1], [3, 3], 1, 1),
        ([2, 2], [5, 5], 4, 1),
        ([1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 1], 6, 1),
    ]

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 1500
        weights = [rng.randint(1, 3) for _ in range(n)]
        values = [rng.randint(0, 7) for _ in range(n)]
        cases.append((weights, values, 1500, 4))
    return cases
