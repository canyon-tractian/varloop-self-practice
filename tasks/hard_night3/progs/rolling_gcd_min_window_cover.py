import math

SPEC = '''
rolling_gcd_min_window_cover(a, T)

Given a circular array `a` of integers and an integer threshold `T`, choose a minimum number of disjoint intervals whose gcds are all at most `T` and which cover every position.

Definitions:
- `a` is circular: index `n` wraps to index `0`.
- An interval is a nonempty contiguous arc on the circle. For `len(a) > 1`, an interval may have length `1 .. len(a) - 1`; the whole circle is not allowed. For `len(a) == 1`, the single element is allowed.
- The gcd of an interval is the gcd of the elements it covers.
- A cover is a set of disjoint intervals whose union is all positions.
- Return the minimum number of intervals in a cover, or `-1` if no cover exists.

Input limits:
- `0 <= len(a) <= 200000`
- `1 <= T <= 10^9`
- `1 <= a[i] <= 10^9`
- The solution must handle the largest sizes in about one second.

Worked example:
`a = [2, 4, 6, 8]`, `T = 2`
- The whole circle is not allowed.
- A valid cover is `[2, 4]` with gcd `2` and `[6, 8]` with gcd `2`.
- Return `2`.
'''

ENTRY = "rolling_gcd_min_window_cover"


def brute(a, T):
    n = len(a)

    def gcd_values(values):
        g = 0
        for v in values:
            g = math.gcd(g, v)
        return g

    def partition_min(indices):
        if not indices:
            return 0
        best = None
        for length in range(1, len(indices) + 1):
            values = [a[idx] for idx in indices[:length]]
            if gcd_values(values) <= T:
                rest = partition_min(indices[length:])
                if rest is not None:
                    candidate = 1 + rest
                    if best is None or candidate < best:
                        best = candidate
        return best

    if n == 0:
        return 0
    if n == 1:
        return 1 if a[0] <= T else -1

    best = None
    for start in range(n):
        for length in range(1, n):
            if (0 - start) % n < length:
                remaining = [(start + length + j) % n for j in range(n - length)]
                rest = partition_min(remaining)
                if rest is not None:
                    candidate = 1 + rest
                    if best is None or candidate < best:
                        best = candidate
    return best if best is not None else -1


def gen_small(rng):
    return [
        ([], 5),
        ([5], 5),
        ([5], 4),
        ([2, 4], 2),
        ([2, 4], 4),
        ([2, 4], 1),
        ([6, 10, 15], 1),
        ([6, 10, 15], 2),
        ([6, 10, 15], 3),
        ([6, 10, 15], 5),
        ([6, 10, 15], 6),
        ([6, 10, 15], 15),
        ([4, 6, 8], 2),
        ([4, 6, 8], 4),
        ([4, 6, 8], 6),
        ([4, 6, 8], 8),
        ([9, 15, 21], 3),
        ([9, 15, 21], 5),
        ([9, 15, 21], 7),
        ([9, 15, 21], 9),
        ([9, 15, 21], 15),
        ([9, 15, 21], 21),
        ([2, 4, 6, 8], 2),
        ([2, 4, 6, 8], 1),
        ([2, 4, 6, 8], 4),
        ([2, 4, 6, 8], 6),
        ([2, 4, 6, 8], 8),
        ([12, 18, 24], 6),
        ([12, 18, 24], 12),
        ([12, 18, 24], 18),
        ([12, 18, 24], 24),
    ]


def gen_large(rng):
    n = 200000
    return [
        ([2] * n, 2),
        ([rng.randint(1, 50) for _ in range(n)], 1),
        ([rng.randint(1, 50) for _ in range(n)], 10 ** 9),
    ]
