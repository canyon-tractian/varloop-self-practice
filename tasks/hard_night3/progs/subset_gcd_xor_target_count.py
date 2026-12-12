import math
import itertools

SPEC = '''
subset_gcd_xor_target_count(values, target, bound)

Count the subsets of the multiset `values` (a list of positive integers) whose bitwise XOR equals `target` and whose greatest common divisor is no larger than `bound`.

Rules:
- The empty subset is allowed. Its XOR is 0 and its gcd is 1.
- `values` has length n with 0 <= n <= 1000; every value is an integer in [1, 20].
- `target` is an integer in [0, 63]; `bound` is an integer in [1, 20].
- Return a single integer: the number of subsets satisfying both conditions.
- The solution must handle the largest inputs in about one second.
- Arguments and return values are plain Python literals.

Worked example: subset_gcd_xor_target_count([2, 4, 6], 0, 2) returns 2: the empty subset and the subset {2, 4, 6}.
'''

ENTRY = "subset_gcd_xor_target_count"

def brute(values, target, bound):
    n = len(values)
    total = 0
    for mask in range(1 << n):
        x = 0
        g = 1
        for i in range(n):
            if (mask >> i) & 1:
                v = values[i]
                x ^= v
                g = math.gcd(g, v)
        if x == target and g <= bound:
            total += 1
    return total

def gen_small(rng):
    cases = [
        ([], 0, 1),
        ([], 1, 1),
        ([5], 5, 5),
        ([5], 5, 4),
        ([5], 0, 1),
        ([2, 4], 6, 2),
        ([2, 4], 6, 1),
        ([3, 6], 5, 3),
        ([3, 6], 5, 2),
        ([1, 2, 3], 0, 1),
        ([7, 7], 0, 7),
        ([7, 7], 0, 6),
        ([20, 10, 5], 15, 5),
        ([1, 1, 2], 0, 1),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 6)
        values = [rng.randint(1, 20) for _ in range(n)]
        cases.append((values, rng.randint(0, 63), rng.randint(1, 20)))
    return cases

def gen_large(rng):
    cases = [
        ([rng.randint(1, 20) for _ in range(1000)], rng.randint(0, 63), rng.randint(1, 20)),
        ([20] * 1000, 0, 20),
        ([rng.randint(1, 20) for _ in range(1000)], rng.randint(0, 63), rng.randint(1, 20)),
    ]
    return cases
