import random

SPEC = '''
rolling_xor_histogram_window_count(a, k, t)

Given a cyclic sequence a of length n, consider every cyclic window of length k starting at index i (indices are taken modulo n). For a window W, let x be the xor of all elements of W. The xor histogram of W is the histogram of the values (w xor x) for w in W.

The window is valid iff:
1. x == 0, and
2. every distinct value in the xor histogram occurs at least t times.

Return the number of valid cyclic windows.

Rules:
- 0 <= n <= 200000.
- 1 <= k <= n.
- 1 <= t <= k.
- Each a[i] is a nonnegative integer less than 2**30.
- Indices are cyclic: a[n] == a[0], etc.
- The solution must handle the largest sizes in about one second.

Worked example:
a = [1, 1, 2, 2], k = 2, t = 2
Cyclic windows: [1,1], [1,2], [2,2], [2,1].
Valid windows are [1,1] and [2,2], so the return value is 2.
'''

ENTRY = "rolling_xor_histogram_window_count"

def brute(a, k, t):
    n = len(a)
    if n == 0:
        return 0
    if k < 1 or k > n or t < 1 or t > k:
        return 0
    total = 0
    for i in range(n):
        window = [a[(i + j) % n] for j in range(k)]
        x = 0
        for v in window:
            x ^= v
        if x != 0:
            continue
        counts = {}
        for v in window:
            key = v ^ x
            counts[key] = counts.get(key, 0) + 1
        if min(counts.values()) >= t:
            total += 1
    return total

def gen_small(rng):
    return [
        ([], 1, 1),
        ([5], 1, 1),
        ([5], 1, 2),
        ([1, 2, 3], 1, 1),
        ([0, 1, 2], 1, 1),
        ([1, 1, 2], 2, 2),
        ([1, 2, 3, 4], 2, 2),
        ([1, 1, 2, 2], 2, 2),
        ([1, 2, 3, 4], 4, 1),
        ([1, 2, 3, 0], 4, 1),
        ([5, 5, 5, 5], 4, 2),
        ([1, 1, 1, 2], 4, 2),
        ([1, 1, 2, 2, 3, 3], 6, 2),
        ([1, 2, 1, 2], 4, 2),
        ([1, 2, 3, 4, 5, 6], 6, 1),
        ([0, 0, 0, 0], 4, 3),
        ([7, 7, 8, 8, 9, 9], 6, 3),
        ([7, 7, 8, 8, 9, 9], 6, 2),
        ([1, 1, 2, 2, 3, 3, 4, 4], 8, 2),
        ([1, 2, 3, 4, 5, 6, 7, 0], 8, 1),
        ([2, 2, 2, 2, 2, 2], 3, 2),
        ([2, 2, 2, 2, 2, 2], 4, 2),
        ([3, 3, 3, 3], 2, 2),
        ([1, 1, 1, 1, 2], 5, 2),
        ([1, 1, 1, 1, 1, 1], 6, 3),
        ([1, 2, 1, 2, 1, 2], 6, 3),
    ]

def gen_large(rng):
    return [
        ([rng.randrange(0, 2 ** 20) for _ in range(200000)], 10000, 2),
        ([rng.randrange(0, 2 ** 20) for _ in range(180000)], 20000, 3),
        ([rng.randrange(0, 2 ** 20) for _ in range(150000)], 50000, 2),
    ]
