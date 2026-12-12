import random
import itertools

SPEC = '''
maximum_weight_increasing_subsequence_with_budget(items, budget)

items is a list of [weight, value] pairs. Each weight is a positive integer,
each value is a nonnegative integer, and budget is a nonnegative integer.

Choose a subsequence of items, preserving their original order, such that the
weights are strictly increasing and the sum of the chosen weights does not
exceed budget. Maximize the sum of the chosen values.

Return the maximum total value as an integer.

Rules:
- The subsequence may be empty.
- Weights must be strictly increasing: w_1 < w_2 < ... < w_k.
- Sum of chosen weights <= budget.
- Only the maximum total value is returned, not the subsequence.

Input limits:
- 0 <= len(items) <= 3000
- 1 <= weight <= 12
- 0 <= value <= 1000
- 0 <= budget <= 40
- A correct solution must handle the largest inputs in about one second.

Worked example:
items = [[1, 5], [2, 10], [3, 20], [2, 100]]
budget = 4
The best strictly increasing weight subsequence is [1, 2] from items 0 and 3,
with weight sum 3 and value sum 105.
Return 105.
'''

ENTRY = "maximum_weight_increasing_subsequence_with_budget"

def brute(items, budget):
    best = 0
    n = len(items)
    for mask in range(1, 1 << n):
        total_weight = 0
        total_value = 0
        last_weight = 0
        valid = True
        for i in range(n):
            if (mask >> i) & 1:
                weight, value = items[i]
                if weight <= last_weight:
                    valid = False
                    break
                total_weight += weight
                if total_weight > budget:
                    valid = False
                    break
                total_value += value
                last_weight = weight
        if valid and total_value > best:
            best = total_value
    return best

def gen_small(rng):
    cases = [
        ([], 0),
        ([], 5),
        ([[1, 5]], 0),
        ([[1, 5]], 1),
        ([[1, 5], [1, 7]], 2),
        ([[2, 10], [2, 20]], 2),
        ([[1, 100], [2, 1], [3, 1]], 6),
        ([[12, 1000]], 11),
        ([[12, 1000]], 12),
        ([[1, 0], [2, 0], [3, 0]], 6),
        ([[1, 5], [2, 10], [3, 20], [2, 100]], 4),
        ([[1, 1], [2, 2], [3, 4], [4, 8]], 10),
        ([[3, 10], [1, 100], [2, 50]], 6),
        ([[1, 5], [2, 5], [3, 5], [4, 5]], 3),
        ([[1, 9], [2, 9], [3, 9]], 2),
        ([[1, 1], [2, 1], [3, 1], [4, 1]], 4),
        ([[1, 7], [2, 8], [3, 9], [4, 10]], 4),
        ([[5, 100], [6, 100], [7, 100]], 12),
        ([[1, 1], [2, 1], [3, 1], [4, 1], [5, 1]], 5),
        ([[1, 50], [2, 50], [3, 50], [4, 50], [5, 50]], 5),
    ]
    for _ in range(15):
        n = rng.randint(0, 5)
        items = [[rng.randint(1, 3), rng.randint(0, 20)] for _ in range(n)]
        budget = rng.randint(0, 6)
        cases.append((items, budget))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        items = [[rng.randint(1, 12), rng.randint(0, 1000)] for _ in range(3000)]
        cases.append((items, 40))
    return cases
