SPEC = '''shortest_xor_balance_window(a, r, k)

Given a list `a` of nonnegative integers, an integer modulus `r`, and an integer residue `k`, find a contiguous window `[start, end)` (0-based, end exclusive) such that:

1. The length `L = end - start` satisfies `L % r == k`.
2. Within the window, positions are numbered from 0 at `start`. The xor of elements at even positions within the window equals the xor of elements at odd positions within the window. The xor of an empty set is 0.

Return the `[start, end)` list of the shortest such window. If several windows have the same minimal length, return the one with the smallest `start`. If no such window exists, return `[]`.

Limits: `0 <= len(a) <= 50000`, `2 <= r <= 7`, `0 <= k < r`, and each value in `a` is between `0` and `2**31 - 1`. The solution must handle the largest sizes in about a second.

Worked example:
`shortest_xor_balance_window([5, 7, 5, 7], 2, 0)` returns `[0, 4]`.
The length is 4, which is congruent to 0 modulo 2. Even positions within the window are `5` and `5`, whose xor is 0; odd positions are `7` and `7`, whose xor is 0. No shorter window satisfies the conditions.'''

ENTRY = "shortest_xor_balance_window"

def brute(a, r, k):
    n = len(a)
    best = None
    for i in range(n):
        for j in range(i + 1, n + 1):
            length = j - i
            if length % r != k:
                continue
            even_xor = 0
            odd_xor = 0
            for p in range(i, j):
                if (p - i) % 2 == 0:
                    even_xor ^= a[p]
                else:
                    odd_xor ^= a[p]
            if even_xor == odd_xor:
                if best is None or length < best[0] or (length == best[0] and i < best[1]):
                    best = (length, i, j)
    if best is None:
        return []
    return [best[1], best[2]]

def gen_small(rng):
    tuples = [
        ([], 2, 0),
        ([], 3, 2),
        ([0], 2, 1),
        ([5], 2, 1),
        ([0], 2, 0),
        ([0, 0], 2, 0),
        ([1, 1], 2, 0),
        ([1, 2], 2, 0),
        ([1, 1, 2, 2], 2, 0),
        ([1, 2, 1, 2], 2, 0),
        ([7, 7, 7, 7], 2, 0),
        ([1, 1, 1, 1], 2, 0),
        ([3, 3, 4, 4], 3, 0),
        ([5, 5], 3, 2),
        ([10**9 + 7, 10**9 + 7], 2, 0),
        ([2**31 - 1, 2**31 - 1], 2, 0),
        ([9, 8, 9, 8, 9], 2, 1),
        ([4, 4, 4, 4, 4], 3, 1),
    ]
    while len(tuples) < 30:
        n = rng.randint(0, 5)
        a = [rng.randint(0, 7) for _ in range(n)]
        r = rng.randint(2, 4)
        k = rng.randint(0, r - 1)
        tuples.append((a, r, k))
    return tuples

def gen_large(rng):
    large = []
    for _ in range(3):
        n = 50000
        a = [rng.getrandbits(31) for _ in range(n)]
        r = 7
        k = rng.randint(0, r - 1)
        large.append((a, r, k))
    return large
