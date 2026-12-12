import math

SPEC = '''
Count subarrays whose successive gcd steps are nonincreasing after normalization.

Signature:
    count_subarrays_with_gcd_nonincreasing_steps(a)

Input: a is a list of positive integers. Let n = len(a). For a subarray a[l:r+1] (0 <= l <= r < n), let G be the gcd of all elements in the subarray. For each adjacent pair i, i+1 with l <= i < r, let g_i = gcd(a[i], a[i+1]) and normalize it as g_i / G. The subarray is valid iff the normalized values g_l/G, g_{l+1}/G, ..., g_{r-1}/G are nonincreasing as i increases. Return the number of valid subarrays.

Limits: 0 <= n <= 20000, 1 <= a[i] <= 10^9. The solution must handle the largest sizes in about a second.

Worked example:
    count_subarrays_with_gcd_nonincreasing_steps([6, 10, 15]) == 5
    (the whole array is invalid; the other five subarrays are valid)
'''

ENTRY = "count_subarrays_with_gcd_nonincreasing_steps"


def brute(a):
    n = len(a)
    total = 0
    for l in range(n):
        for r in range(l, n):
            g_all = 0
            for x in a[l:r + 1]:
                g_all = math.gcd(g_all, x)
            ok = True
            prev = None
            for i in range(l, r):
                g_i = math.gcd(a[i], a[i + 1])
                norm = g_i // g_all
                if prev is not None and norm > prev:
                    ok = False
                    break
                prev = norm
            if ok:
                total += 1
    return total


def gen_small(rng):
    arrays = [
        [],
        [1],
        [2],
        [1, 1],
        [1, 2],
        [2, 1],
        [2, 2],
        [6, 9, 15],
        [15, 9, 6],
        [12, 18, 24],
        [4, 6, 9],
        [8, 12, 18],
        [10, 15, 25],
        [6, 10, 15],
        [9, 12, 18],
        [2, 4, 8],
        [8, 4, 2],
        [1, 2, 4, 8],
        [8, 4, 2, 1],
        [5, 5, 5, 5],
        [3, 6, 12, 24],
        [24, 12, 6, 3],
        [7, 14, 28],
        [28, 14, 7],
        [9, 15, 25],
        [25, 15, 9],
        [6, 6, 3],
        [3, 6, 6],
        [1, 3, 9, 27],
        [27, 9, 3, 1],
    ]
    while len(arrays) < 34:
        n = rng.randint(0, 5)
        arr = [rng.choice([1, 2, 3, 4, 6, 8, 9, 12]) for _ in range(n)]
        arrays.append(arr)
    return [(arr,) for arr in arrays]


def gen_large(rng):
    n = 20000
    arr1 = [rng.randint(1, 10 ** 9) for _ in range(n)]
    arr2 = [2 ** (i % 20) for i in range(n)]
    arr3 = [rng.choice([1, 2, 3, 4, 6, 9, 12, 18, 24, 36]) for _ in range(n)]
    return [(arr1,), (arr2,), (arr3,)]
