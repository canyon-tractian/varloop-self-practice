import math
import random

SPEC = '''
gcd_xor_window_pair_count(a, w, lo, hi, thr)

Given a list `a` of n positive integers, a window radius `w`, and nonnegative integers `lo`, `hi`, and `thr`, count ordered index pairs `(i, j)` such that:

- `0 <= i < j < n`
- `j - i <= w`
- the segment `a[i:j + 1]` has gcd `g` with `lo <= g <= hi`
- the xor of that same segment, computed as `p[j + 1] ^ p[i]` where `p[0] = 0` and `p[k] = p[k - 1] ^ a[k - 1]`, is strictly below `thr`

Return the number of such pairs.

Rules:
- `a` contains positive integers.
- `0 <= w <= 500`.
- `1 <= lo <= hi <= 10**9`.
- `0 <= thr <= 2**32`.
- `n` may be as large as 200000.
- The solution must handle the largest allowed inputs in about a second.

Worked example:
`gcd_xor_window_pair_count([6, 10, 15, 21], 2, 1, 10, 5)` returns `1`.
The only qualifying pair is `(0, 2)`: segment `[6, 10, 15]`, gcd `1`, xor `3 < 5`.
'''

ENTRY = "gcd_xor_window_pair_count"


def brute(a, w, lo, hi, thr):
    n = len(a)
    p = [0] * (n + 1)
    for k in range(n):
        p[k + 1] = p[k] ^ a[k]

    count = 0
    for i in range(n):
        for j in range(i + 1, n):
            if j - i > w:
                break
            g = 0
            x = 0
            for k in range(i, j + 1):
                g = math.gcd(g, a[k])
                x ^= a[k]
            if lo <= g <= hi and x < thr:
                count += 1
    return count


def gen_small(rng):
    return [
        ([], 2, 1, 10, 100),
        ([5], 2, 1, 10, 100),
        ([5], 0, 1, 10, 100),
        ([2, 4], 1, 1, 10, 100),
        ([2, 4], 0, 1, 10, 100),
        ([6, 10, 15, 21], 2, 1, 10, 5),
        ([6, 10, 15, 21], 2, 1, 10, 3),
        ([6, 10, 15, 21], 2, 1, 10, 4),
        ([6, 10, 15, 21], 2, 2, 10, 5),
        ([6, 10, 15, 21], 2, 1, 1, 5),
        ([6, 10, 15, 21], 2, 1, 10, 100),
        ([7, 7, 7], 2, 7, 7, 0),
        ([7, 7, 7], 2, 7, 7, 1),
        ([1, 2, 3, 4, 5], 1, 1, 10, 100),
        ([1, 2, 3, 4, 5], 2, 1, 10, 100),
        ([12, 18, 24], 2, 6, 6, 100),
        ([9, 15, 25], 2, 5, 5, 100),
        ([8, 12, 20], 2, 4, 4, 100),
        ([3, 6, 9, 12], 3, 3, 3, 100),
        ([5, 10, 20, 40], 1, 5, 5, 100),
        ([2, 3, 5, 7], 2, 1, 100, 1),
        ([4, 4, 4, 4], 3, 4, 4, 0),
        ([4, 4, 4, 4], 3, 4, 4, 1),
        ([1, 1, 2, 2], 2, 1, 2, 100),
        ([100, 200, 300], 2, 100, 100, 1000),
        ([6, 9, 15], 2, 3, 3, 100),
        ([2, 4, 8, 16], 3, 2, 2, 100),
        ([5, 15, 25, 35], 2, 5, 5, 100),
        ([7, 14, 21, 28], 2, 7, 7, 100),
        ([9, 12, 18, 27], 2, 3, 9, 50),
    ]


def gen_large(rng):
    tuples = []
    for thr in (1000, 4096, 65536):
        a = [rng.randint(1, 1000) for _ in range(200000)]
        tuples.append((a, 500, 1, 10 ** 9, thr))
    return tuples
