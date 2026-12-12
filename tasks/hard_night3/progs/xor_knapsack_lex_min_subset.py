import random
import itertools

SPEC = '''
xor_knapsack_lex_min_subset(values, weights, target, budget)

You are given n items. Item i has nonnegative integer value values[i] and positive integer weight weights[i].
Selecting item i consumes bit_length(values[i]) bits from a bit budget (bit_length(0) = 0) and adds weights[i] to the total weight.
The XOR of the selected values must equal target.

Return the 0-based list of selected item indices, sorted increasingly, that:
1. satisfies the XOR target and the bit budget,
2. minimizes the sum of selected weights,
3. among all subsets achieving that minimum weight, is lexicographically smallest as a sorted index list.

Lexicographic order compares index lists element by element; if one list is a prefix of another, the shorter list is smaller.
If no subset satisfies the constraints, return None.

Limits: 0 <= n <= 80; values are integers 0..255; weights are integers 1..30; target is an integer 0..255; budget is an integer 0..40.
A solution must handle the largest sizes in about a second.

Worked example:
values = [3, 5, 6]
weights = [1, 2, 4]
target = 6
budget = 5
bit_length(3)=2, bit_length(5)=3, bit_length(6)=3.
Subset [0, 1] has XOR 3 ^ 5 = 6, bit cost 2 + 3 = 5, weight 1 + 2 = 3.
Subset [2] has XOR 6, bit cost 3, weight 4.
The minimum weight is 3, so the return value is [0, 1].
'''

ENTRY = "xor_knapsack_lex_min_subset"


def brute(values, weights, target, budget):
    n = len(values)
    best_weight = None
    best_subset = None
    for size in range(0, n + 1):
        for idxs in itertools.combinations(range(n), size):
            xor_value = 0
            bits = 0
            weight = 0
            for i in idxs:
                v = values[i]
                xor_value ^= v
                bits += v.bit_length()
                weight += weights[i]
            if xor_value != target or bits > budget:
                continue
            subset = list(idxs)
            if best_weight is None or weight < best_weight or (weight == best_weight and subset < best_subset):
                best_weight = weight
                best_subset = subset
    return best_subset


def gen_small(rng):
    tuples = [
        ([], [], 0, 0),
        ([], [], 5, 10),
        ([5], [3], 5, 3),
        ([5], [3], 6, 3),
        ([0], [7], 0, 0),
        ([3, 5], [1, 2], 6, 4),
        ([3, 5], [1, 2], 6, 5),
        ([1, 1], [5, 1], 0, 4),
        ([1, 1], [5, 1], 1, 4),
        ([2, 3], [4, 4], 1, 4),
        ([4, 4], [9, 9], 0, 4),
        ([8, 8, 8], [1, 2, 3], 8, 4),
        ([8, 8, 8], [1, 2, 3], 0, 8),
        ([7, 7], [2, 2], 0, 3),
        ([15, 15], [2, 2], 0, 4),
        ([15, 15], [2, 2], 0, 8),
        ([9, 9], [3, 3], 0, 8),
        ([6, 6], [2, 2], 0, 4),
        ([6, 6], [2, 2], 0, 6),
        ([6, 6], [2, 2], 6, 6),
        ([6, 6], [2, 2], 6, 3),
        ([10, 10], [5, 1], 10, 4),
        ([10, 10], [5, 1], 10, 3),
        ([12, 12], [5, 1], 12, 4),
        ([12, 12], [5, 1], 12, 3),
        ([14, 14], [5, 1], 14, 4),
        ([14, 14], [5, 1], 14, 3),
        ([13, 13], [5, 1], 13, 4),
        ([13, 13], [5, 1], 13, 3),
        ([11, 11], [5, 1], 11, 4),
        ([11, 11], [5, 1], 11, 3),
    ]
    for _ in range(5):
        n = rng.randint(0, 6)
        values = [rng.randint(0, 255) for _ in range(n)]
        weights = [rng.randint(1, 9) for _ in range(n)]
        target = rng.randint(0, 255)
        budget = rng.randint(0, 12)
        tuples.append((values, weights, target, budget))
    return tuples


def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 80
        values = [rng.randint(1, 255) for _ in range(n)]
        weights = [rng.randint(1, 30) for _ in range(n)]
        target = values[0] ^ values[1]
        if target == 0:
            target = values[0]
            budget = min(40, values[0].bit_length() + 8)
        else:
            budget = min(40, values[0].bit_length() + values[1].bit_length() + 8)
        tuples.append((values, weights, target, budget))
    return tuples
