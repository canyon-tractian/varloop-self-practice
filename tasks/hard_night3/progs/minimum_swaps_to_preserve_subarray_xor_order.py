import itertools

SPEC = '''
minimum_swaps_to_preserve_subarray_xor_order(a, threshold, order)

You are given a list `a` of n non-negative integers, an integer `threshold`, and a list `order` of distinct indices into `a`, already sorted in increasing order.

Choose a permutation `p` of the indices `0..n-1`, meaning the final array is `[a[p[0]], a[p[1]], ..., a[p[n-1]]]`, such that:
1. The relative order of the indices in `order` is preserved: if `u` and `v` are in `order` and `u < v`, then `u` appears before `v` in `p`.
2. For every adjacent pair in the final array, the bitwise XOR of the two values is not greater than `threshold`.

Return the minimum number of adjacent swaps needed to transform the original array into such a final array. The minimum adjacent-swap count from the identity permutation to `p` is the number of inversions in `p`. Return `-1` if no valid permutation exists.

Input limits: 0 <= n <= 2000, 0 <= a[i] <= 10^9, 0 <= threshold <= 10^9, and `order` is a sorted list of distinct indices. The solution must handle the largest sizes in about one second.

Worked example:
minimum_swaps_to_preserve_subarray_xor_order([1, 2, 3], 2, []) == 1
Reason: the final array [1, 3, 2] has adjacent XORs 1 ^ 3 = 2 and 3 ^ 2 = 1, both <= 2, and it differs from [1, 2, 3] by one adjacent swap.
'''

ENTRY = "minimum_swaps_to_preserve_subarray_xor_order"


def brute(a, threshold, order):
    n = len(a)
    order_set = set(order)
    best = None

    def order_ok(p):
        seen = [i for i in p if i in order_set]
        return seen == list(order)

    def inversion_count(p):
        inv = 0
        for i in range(len(p)):
            for j in range(i + 1, len(p)):
                if p[i] > p[j]:
                    inv += 1
        return inv

    for p in itertools.permutations(range(n)):
        if not order_ok(p):
            continue
        ok = True
        for i in range(n - 1):
            if (a[p[i]] ^ a[p[i + 1]]) > threshold:
                ok = False
                break
        if not ok:
            continue
        swaps = inversion_count(p)
        if best is None or swaps < best:
            best = swaps

    return -1 if best is None else best


def gen_small(rng):
    tuples = [
        ([], 0, []),
        ([5], 10, []),
        ([7, 7], 0, []),
        ([1, 2, 3], 2, []),
        ([0, 0, 0], 0, []),
        ([5, 5, 5], 0, []),
        ([1, 2, 3, 4], 1, [0, 3]),
        ([9, 8, 7, 6, 5], 15, [0, 4]),
        ([3, 1, 4, 1, 5], 6, [1, 3]),
        ([2, 4, 6, 8], 3, [0, 2]),
    ]
    while len(tuples) < 30:
        n = rng.randint(0, 5)
        a = [rng.randint(0, 7) for _ in range(n)]
        threshold = rng.randint(0, 7)
        order = sorted(rng.sample(range(n), rng.randint(0, n)))
        tuples.append((a, threshold, order))
    return tuples


def gen_large(rng):
    n = 2000
    a1 = [rng.randint(0, 10 ** 9) for _ in range(n)]
    a2 = [rng.randint(0, 10 ** 9) for _ in range(n)]
    a3 = [rng.randint(0, 10 ** 9) for _ in range(n)]
    order2 = list(range(0, n, 100))
    order3 = list(range(1, n, 200))
    return [
        (a1, 10 ** 9, []),
        (a2, 10 ** 9, order2),
        (a3, 10 ** 9, order3),
    ]
