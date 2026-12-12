import random
import math

SPEC = '''
min_weight_partition_gcd_class_with_xor_caps(values, cap, class_weights)

Partition the nonempty list `values` into one or more contiguous nonempty groups.
For each group compute:
- `g = gcd(values in group)` using math.gcd;
- `x = bitwise XOR of values in group`.

A group is valid only when `x < cap`.
The weight of a valid group is `class_weights.get(g, 0)`.
The objective is the sum of group weights over all groups.

Return the minimum possible total weight as an integer.
Return `-1` if no partition satisfies the constraint.
If several partitions have the same minimum weight, return only the minimum weight.

Input limits:
- `0 <= len(values) <= 160`
- each value is an integer in `[0, 10**9]`
- `0 <= cap <= 10**6`
- `class_weights` is a dict from nonnegative integers to nonnegative integers
- values in `class_weights` are in `[0, 10**6]`
- the solution must handle `len(values) = 160` in about one second total

Worked example:
values = [6, 9, 15]
cap = 8
class_weights = {3: 5, 6: 1, 9: 2, 15: 4}

Valid partitions include [6], [9, 15] with weight 1 + 5 = 6, and [6, 9, 15] with xor 0, gcd 3, weight 5.
Therefore the function returns 5.
'''

ENTRY = "min_weight_partition_gcd_class_with_xor_caps"


def brute(values, cap, class_weights):
    n = len(values)

    def rec(i, weight):
        if i == n:
            return weight
        best = None
        cur_xor = 0
        cur_gcd = 0
        for j in range(i, n):
            cur_xor ^= values[j]
            cur_gcd = values[j] if j == i else math.gcd(cur_gcd, values[j])
            if cur_xor < cap:
                w = class_weights.get(cur_gcd, 0)
                res = rec(j + 1, weight + w)
                if res is not None and (best is None or res < best):
                    best = res
        return best

    res = rec(0, 0)
    return -1 if res is None else res


def gen_small(rng):
    tuples = [
        ([], 10, {}),
        ([5], 10, {5: 3}),
        ([5], 5, {5: 3}),
        ([6, 9, 15], 8, {3: 5, 6: 1, 9: 2, 15: 4}),
        ([6, 9, 15], 8, {3: 5, 6: 1, 9: 2, 15: 4}),
        ([0, 0, 0], 1, {0: 7}),
        ([1, 2, 3], 4, {1: 1, 2: 2, 3: 3}),
        ([2, 3], 4, {1: 1, 2: 1, 3: 1}),
        ([4, 4], 8, {4: 2, 1: 5}),
        ([7, 7, 7], 8, {7: 4}),
        ([8, 1], 9, {1: 9, 8: 1}),
        ([8, 1], 8, {1: 9, 8: 1}),
        ([10, 20], 31, {10: 1, 20: 1, 5: 2}),
        ([12, 18], 6, {6: 3, 2: 1}),
        ([9, 6, 15], 8, {3: 5, 6: 1, 9: 2, 15: 4}),
        ([1, 1, 1, 1], 2, {1: 1}),
        ([2, 4, 8], 15, {2: 1, 4: 1, 8: 1}),
        ([3, 5, 7], 15, {1: 1, 3: 2, 5: 3, 7: 4}),
        ([6, 10, 15], 20, {1: 1, 2: 1, 3: 1, 5: 1, 6: 1, 10: 1, 15: 1}),
        ([0, 5, 0], 5, {5: 2, 0: 9}),
        ([5, 0, 5], 5, {5: 2, 0: 9}),
    ]
    while len(tuples) < 30:
        n = rng.randint(0, 4)
        values = [rng.randint(0, 12) for _ in range(n)]
        cap = rng.randint(0, 16)
        class_weights = {
            rng.randint(1, 20): rng.randint(0, 5)
            for _ in range(rng.randint(1, 4))
        }
        tuples.append((values, cap, class_weights))
    return tuples[:30]


def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 160
        values = [rng.randint(1, 10 ** 6) for _ in range(n)]
        cap = rng.randint(1, 10 ** 6)
        class_weights = {
            g: rng.randint(0, 100)
            for g in [1, 2, 3, 5, 7, 11, 13, 17, 19, 23]
        }
        tuples.append((values, cap, class_weights))
    return tuples
