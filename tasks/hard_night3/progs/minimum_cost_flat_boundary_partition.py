import itertools

SPEC = '''
minimum_cost_flat_boundary_partition(weights, parities, left_boundary, right_boundary, target_xor)

Given n lattice items with integer weights and xor parity bits, partition the indices into two sets A and B of equal size. The xor parity of a set is the bitwise xor of the parity bits in that set; the xor of an empty set is 0.

Rules:
- len(weights) == len(parities) == n.
- If n is odd, or the two input lengths differ, return None.
- If n == 0, return abs(0 - left_boundary) + abs(0 - right_boundary) when target_xor == 0, otherwise return None.
- Otherwise choose A with exactly n // 2 indices; B is the remaining indices.
- The xor parity constraint is xor(parities[i] for i in A) == target_xor and xor(parities[i] for i in B) == target_xor.
- The chamfer boundary length is abs(sum(weights[i] for i in A) - left_boundary) + abs(sum(weights[i] for i in B) - right_boundary).
- Return the minimum such length, or None if no partition satisfies the xor constraint.

Input size limits: 0 <= n <= 36; weights and boundary values are integers in [-10^9, 10^9]; parities and target_xor are 0 or 1. A correct solution must handle the largest inputs in about a second.

Worked example:
minimum_cost_flat_boundary_partition([1, 2, 3, 4], [0, 0, 0, 0], 4, 6, 0)
returns 0, using A = {0, 2} with sum 4 and B = {1, 3} with sum 6.
'''

ENTRY = "minimum_cost_flat_boundary_partition"

def brute(weights, parities, left_boundary, right_boundary, target_xor):
    n = len(weights)
    if n != len(parities):
        return None
    if n % 2 != 0:
        return None
    if n == 0:
        if target_xor == 0:
            return abs(0 - left_boundary) + abs(0 - right_boundary)
        return None

    half = n // 2
    total_weight = sum(weights)
    xor_all = 0
    for p in parities:
        xor_all ^= p

    best = None
    for combo in itertools.combinations(range(n), half):
        combo_set = set(combo)
        xor_a = 0
        sum_a = 0
        for i in combo:
            xor_a ^= parities[i]
            sum_a += weights[i]
        xor_b = xor_all ^ xor_a
        if xor_a != target_xor or xor_b != target_xor:
            continue
        sum_b = total_weight - sum_a
        cost = abs(sum_a - left_boundary) + abs(sum_b - right_boundary)
        if best is None or cost < best:
            best = cost
    return best

def gen_small(rng):
    cases = [
        ([], [], 0, 0, 0),
        ([], [], 2, 3, 0),
        ([], [], 0, 0, 1),
        ([7], [0], 0, 0, 0),
        ([1, 2], [0, 0], 0, 0, 0),
        ([1, 2, 3, 4], [0, 0, 0, 0], 4, 6, 0),
        ([5, 5, 5, 5], [0, 0, 0, 0], 5, 5, 0),
        ([1, 2, 3, 4, 5, 6], [0, 0, 0, 0, 0, 0], 9, 6, 0),
        ([10, 20, 30, 40], [1, 1, 0, 0], 0, 0, 0),
        ([1, 2, 3, 4], [1, 1, 1, 1], 0, 0, 0),
        ([100, 100, 100, 100], [0, 0, 0, 0], 150, 50, 0),
        ([1, 1, 1, 1, 1, 1], [0, 0, 0, 0, 0, 0], 3, 3, 0),
    ]
    while len(cases) < 25:
        n = rng.choice([0, 2, 4, 6, 8])
        weights = [rng.randint(-20, 20) for _ in range(n)]
        parities = [0] * n
        if n >= 2 and rng.random() < 0.5:
            i, j = rng.sample(range(n), 2)
            parities[i] = 1
            parities[j] = 1
        left = rng.randint(-10, 30)
        right = rng.randint(-10, 30)
        cases.append((weights, parities, left, right, 0))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 36
        weights = [rng.randint(1, 1000) for _ in range(n)]
        parities = [0] * n
        total = sum(weights)
        left = rng.randint(0, total)
        right = rng.randint(0, total)
        cases.append((weights, parities, left, right, 0))
    return cases
