import random
import itertools

SPEC = '''
max_weight_inc_seq_xor_budget(items, budget)

items is a list of (value, weight) pairs. Choose a strictly increasing subsequence by value.
The chosen weights must have bitwise xor <= budget. Maximize the sum of chosen weights.
Return a tuple (best_weight, best_length): the maximum achievable weight, and among subsequences
achieving that weight, the maximum number of chosen items. The empty subsequence is valid and returns (0, 0).

Rules:
- Values are integers in [0, 10**9]. Weights are nonnegative integers in [0, 10**9].
- budget is a nonnegative integer in [0, 2**64 - 1].
- "Increasing" means strictly increasing value; equal values cannot both be chosen.
- xor is bitwise xor of the chosen weights.
- Return only plain Python literals: tuple of two ints.

Input size limits:
- len(items) up to 200000.
- A correct solution must handle the largest sizes in about a second.

Worked example:
items = [(1, 5), (2, 3), (3, 4), (4, 1)]
budget = 7
The subsequence (1, 5), (2, 3), (3, 4) is increasing, has xor 5 ^ 3 ^ 4 = 2 <= 7,
weight 5 + 3 + 4 = 12, and length 3.
Return (12, 3).
'''

ENTRY = "max_weight_inc_seq_xor_budget"

def brute(items, budget):
    best_weight = 0
    best_length = 0
    n = len(items)
    for size in range(0, n + 1):
        for idxs in itertools.combinations(range(n), size):
            ok = True
            for a, b in zip(idxs, idxs[1:]):
                if items[a][0] >= items[b][0]:
                    ok = False
                    break
            if not ok:
                continue
            x = 0
            weight = 0
            for i in idxs:
                x ^= items[i][1]
                weight += items[i][1]
            if x > budget:
                continue
            if weight > best_weight or (weight == best_weight and size > best_length):
                best_weight = weight
                best_length = size
    return (best_weight, best_length)

def gen_small(rng):
    return [
        ([], 0),
        ([], 10**9),
        ([(5, 7)], 0),
        ([(5, 7)], 7),
        ([(5, 7)], 6),
        ([(1, 0), (2, 0)], 0),
        ([(1, 5), (2, 3), (3, 4), (4, 1)], 7),
        ([(1, 1), (2, 1)], 0),
        ([(1, 1), (2, 1)], 1),
        ([(1, 2), (2, 2), (3, 2)], 0),
        ([(1, 8), (2, 8), (3, 8)], 0),
        ([(1, 3), (2, 3), (3, 3)], 3),
        ([(1, 5), (2, 5), (3, 5)], 5),
        ([(1, 6), (2, 6), (3, 6)], 6),
        ([(1, 9), (2, 9), (3, 9)], 8),
        ([(1, 10), (2, 10), (3, 10)], 9),
        ([(1, 1), (2, 2), (3, 4), (4, 8)], 15),
        ([(1, 1), (2, 2), (3, 4), (4, 8)], 14),
        ([(1, 100), (2, 100), (3, 100)], 0),
        ([(1, 5), (1, 9), (2, 1)], 0),
        ([(1, 7), (2, 7), (3, 7), (4, 7)], 7),
        ([(1, 7), (2, 7), (3, 7)], 7),
        ([(1, 7), (2, 7)], 0),
        ([(1, 0), (2, 0), (3, 0)], 0),
        ([(1, 5), (2, 5), (3, 5), (4, 5)], 5),
        ([(1, 6), (2, 3), (3, 5)], 7),
        ([(1, 12), (2, 3), (3, 5)], 7),
        ([(1, 1), (2, 2), (3, 3), (4, 4)], 0),
        ([(1, 9), (2, 6), (3, 15)], 8),
        ([(1, 1), (2, 2), (3, 3)], 0),
    ]

def gen_large(rng):
    cases = []
    n = 200000
    for _ in range(3):
        values = list(range(1, n + 1))
        rng.shuffle(values)
        weights = [rng.randint(1, 10**9) for _ in range(n)]
        items = list(zip(values, weights))
        cases.append((items, 2**64 - 1))
    return cases
