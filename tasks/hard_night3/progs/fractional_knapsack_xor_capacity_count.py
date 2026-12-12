import random
import itertools

SPEC = '''
fractional_knapsack_xor_capacity_count(weights, xor_values, capacity, target_xor)

Count the number of subsets of the given items whose total weight equals capacity exactly and whose xor of the xor_values equals target_xor.

Arguments:
- weights: list of int, length n.
- xor_values: list of int, length n.
- capacity: int, nonnegative.
- target_xor: int, nonnegative.

Return:
- int: exact number of subsets satisfying both conditions. The empty subset is valid when capacity == 0 and target_xor == 0.

Rules:
- Each item may be included at most once.
- Weights and xor_values are independent; xor is bitwise xor of the xor_values of included items.
- Return the exact count, not a modulo.

Input size limits:
- 0 <= n <= 200
- 0 <= weights[i] <= 10
- 0 <= xor_values[i] <= 3
- 0 <= capacity <= 20
- 0 <= target_xor <= 3
- A solution must handle the largest sizes in about one second.

Worked example:
weights = [2, 3, 4]
xor_values = [1, 2, 3]
capacity = 5
target_xor = 3
Returns 1, because only the subset {0, 1} has weight 2 + 3 = 5 and xor 1 ^ 2 = 3.
'''

ENTRY = "fractional_knapsack_xor_capacity_count"

def brute(weights, xor_values, capacity, target_xor):
    n = len(weights)
    count = 0
    for size in range(n + 1):
        for subset in itertools.combinations(range(n), size):
            total_weight = sum(weights[i] for i in subset)
            total_xor = 0
            for i in subset:
                total_xor ^= xor_values[i]
            if total_weight == capacity and total_xor == target_xor:
                count += 1
    return count

def gen_small(rng):
    tuples = [
        ([], [], 0, 0),
        ([], [], 0, 1),
        ([], [], 1, 0),
        ([5], [7], 5, 7),
        ([5], [7], 5, 8),
        ([1, 1], [1, 1], 2, 0),
        ([1, 1], [1, 2], 2, 3),
        ([2, 2], [3, 3], 4, 0),
        ([1, 2, 3], [1, 2, 3], 6, 0),
        ([1, 2, 3], [1, 2, 3], 6, 1),
        ([3, 3, 3], [1, 1, 1], 6, 1),
        ([4, 4], [2, 2], 8, 0),
        ([1, 1, 1], [1, 1, 1], 3, 1),
        ([2, 2, 2], [3, 3, 3], 6, 3),
        ([1, 2], [3, 3], 3, 0),
        ([5, 5], [0, 0], 10, 0),
        ([0, 0], [5, 5], 0, 0),
        ([0], [9], 0, 9),
        ([1, 1, 2], [1, 2, 3], 4, 0),
        ([2, 3, 4, 5], [0, 1, 2, 3], 9, 0),
    ]
    while len(tuples) < 30:
        n = rng.randint(0, 4)
        weights = [rng.randint(0, 4) for _ in range(n)]
        xor_values = [rng.randint(0, 3) for _ in range(n)]
        capacity = rng.randint(0, 8)
        target_xor = rng.randint(0, 3)
        tuples.append((weights, xor_values, capacity, target_xor))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 200
        weights = [rng.randint(1, 10) for _ in range(n)]
        xor_values = [rng.randint(0, 3) for _ in range(n)]
        capacity = 20
        target_xor = rng.randint(0, 3)
        tuples.append((weights, xor_values, capacity, target_xor))
    return tuples
