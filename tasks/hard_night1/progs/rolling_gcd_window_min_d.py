SPEC = '''
rolling_gcd_window_min_d(a, k)

You are given a cyclic array a of positive integers and an integer window length k.
For a nonempty array, 1 <= k <= len(a). For an empty array, k is 0.
A length-k cyclic window starting at index i consists of a[(i + j) % n] for j = 0, 1, ..., k - 1, where n = len(a).

Return the smallest integer d > 1 such that every length-k cyclic window contains at least one element divisible by d.
If no such integer d > 1 exists, return 0.

Input size limits: len(a) is at most 1500, 1 <= k <= len(a) for nonempty input, and every element is an integer between 1 and 1000 inclusive. The solution must handle the largest sizes in about one second.

Worked example:
rolling_gcd_window_min_d([6, 15, 10], 2)
The cyclic windows are [6, 15], [15, 10], and [10, 6]. The smallest d > 1 that divides at least one element in every window is 2, so the return value is 2.
'''

ENTRY = "rolling_gcd_window_min_d"

def brute(a, k):
    if not a:
        return 0
    n = len(a)
    if k < 1 or k > n:
        return 0
    max_value = max(a)
    if max_value < 2:
        return 0
    for d in range(2, max_value + 1):
        ok = True
        for start in range(n):
            found = False
            for j in range(k):
                if a[(start + j) % n] % d == 0:
                    found = True
                    break
            if not found:
                ok = False
                break
        if ok:
            return d
    return 0

def gen_small(rng):
    return [
        ([], 0),
        ([1], 1),
        ([1, 1], 2),
        ([2], 1),
        ([4], 1),
        ([9], 1),
        ([6], 1),
        ([2, 3], 2),
        ([3, 5], 2),
        ([2, 3], 1),
        ([6, 10], 1),
        ([6, 9], 1),
        ([2, 4, 6], 2),
        ([3, 5, 7], 2),
        ([2, 3, 5], 3),
        ([4, 6, 9], 2),
        ([9, 15, 21], 2),
        ([25, 35, 55], 2),
        ([7, 11, 13], 3),
        ([8, 9, 10], 2),
        ([9, 10, 11], 2),
        ([2, 9, 4], 2),
        ([1, 2, 3], 2),
        ([6, 15, 10], 2),
        ([9, 12, 15], 2),
        ([14, 21, 35], 2),
        ([2, 3, 4, 5], 3),
        ([3, 5, 7, 9], 3),
        ([4, 9, 16], 3),
        ([1, 1, 1, 2], 2),
    ]

def gen_large(rng):
    return [
        ([997] * 1500, 750),
        ([991] * 1500, 1000),
        ([983] * 1500, 750),
    ]
