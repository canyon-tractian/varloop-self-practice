import math

SPEC = '''
minimum_partition_weight_by_gcd_class(values, c, residue_modulus, gcd_weight, class_penalty)

Partition the list `values` into one or more contiguous nonempty groups. For a group `g`, define:

- `gcd_g`: the greatest common divisor of the values in `g`. For a one-element group, `gcd_g` is that value.
- `classes_g`: the set of `x % residue_modulus` for `x` in `g`.
- `excess_g`: `max(0, len(classes_g) - c)`.
- `group_cost(g)`: `gcd_weight * gcd_g + class_penalty * excess_g`.

The total cost of a partition is the sum of `group_cost(g)` over all groups. Return the minimum possible total cost as an integer. The empty list has cost `0`.

Constraints:
- `values` is a list of positive integers, length `n`, with `0 <= n <= 1000`.
- Each value is between `1` and `1_000_000`.
- `c` is an integer with `0 <= c <= 3`.
- `residue_modulus` is an integer with `2 <= residue_modulus <= 5`.
- `gcd_weight` is an integer with `0 <= gcd_weight <= 100`.
- `class_penalty` is an integer with `0 <= class_penalty <= 1000`.
- The solution must handle the largest inputs in about a second.

Worked example:
`minimum_partition_weight_by_gcd_class([6, 10, 15], 1, 5, 2, 7)` returns `9`.
The best partition is `[6, 10, 15]`: `gcd_g = 1`, `classes_g = {1, 0}`, `excess_g = 1`, so the cost is `2 * 1 + 7 * 1 = 9`.
'''

ENTRY = "minimum_partition_weight_by_gcd_class"

def brute(values, c, residue_modulus, gcd_weight, class_penalty):
    n = len(values)
    if n == 0:
        return 0

    def group_cost(group):
        g = 0
        for v in group:
            g = math.gcd(g, v)
        classes = set(v % residue_modulus for v in group)
        excess = max(0, len(classes) - c)
        return gcd_weight * g + class_penalty * excess

    best = None

    def rec(start, total):
        nonlocal best
        if start == n:
            if best is None or total < best:
                best = total
            return
        for end in range(start + 1, n + 1):
            rec(end, total + group_cost(values[start:end]))

    rec(0, 0)
    return best

def gen_small(rng):
    tuples = [
        ([], 1, 2, 1, 1),
        ([1], 0, 2, 5, 3),
        ([10**6], 2, 5, 7, 11),
        ([10**6, 10**6], 1, 2, 2, 4),
        ([2, 4], 1, 2, 0, 0),
        ([1, 2, 3], 3, 3, 0, 0),
        ([2, 3, 5, 7], 0, 2, 1, 2),
        ([6, 10, 15], 1, 5, 2, 7),
        ([4, 6, 8, 10], 1, 2, 1, 1),
        ([9, 15, 21], 0, 3, 1, 1),
        ([2, 4, 8, 16], 1, 2, 3, 2),
        ([7, 8, 9, 10], 1, 2, 1, 5),
        ([5, 10, 15, 20], 1, 5, 2, 3),
        ([1, 2, 4, 8, 16], 2, 2, 1, 1),
        ([3, 6, 9, 12, 15], 1, 3, 1, 2),
        ([2, 3, 4, 5, 6], 1, 2, 2, 4),
        ([10, 20, 30, 40, 50], 2, 5, 1, 1),
        ([1, 1, 1, 1, 1, 1], 0, 2, 1, 1),
        ([2, 2, 2, 2], 0, 2, 1, 1),
        ([3, 3, 3], 1, 2, 5, 0),
        ([4, 6, 9, 15], 1, 3, 1, 2),
        ([8, 12, 18], 1, 2, 1, 1),
        ([5, 7, 11, 13], 1, 2, 1, 1),
        ([6, 9, 12, 15, 18], 1, 3, 1, 1),
        ([7, 14, 21, 28], 0, 7 if False else 2, 1, 1),
    ]
    while len(tuples) < 30:
        n = rng.randint(0, 7)
        values = [rng.randint(1, 12) for _ in range(n)]
        c = rng.randint(0, 2)
        residue_modulus = rng.randint(2, 4)
        gcd_weight = rng.randint(0, 3)
        class_penalty = rng.randint(0, 5)
        tuples.append((values, c, residue_modulus, gcd_weight, class_penalty))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 1000
        values = [rng.randint(1, 1_000_000) for _ in range(n)]
        c = rng.randint(0, 2)
        residue_modulus = rng.randint(2, 5)
        gcd_weight = rng.randint(0, 3)
        class_penalty = rng.randint(0, 5)
        tuples.append((values, c, residue_modulus, gcd_weight, class_penalty))
    return tuples
