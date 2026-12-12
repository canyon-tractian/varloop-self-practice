import random

SPEC = '''
min_xor_pair_count_under_lex_limit(values, k)

Given a list `values` of n nonnegative integers and an integer `k`, consider every unordered pair of indices (i, j) with 0 <= i < j < n. Let `x = values[i] ^ values[j]`.

Find the smallest `x <= k` that occurs as the xor of at least one pair. Return a tuple:

    (x, pair_count, first_pair)

where `pair_count` is the number of unordered pairs (i < j) whose xor equals `x`, and `first_pair` is the lexicographically smallest index pair (i, j), comparing i first and then j, among pairs whose xor equals `x`. If no pair has xor <= k, return `(None, 0, None)`.

Rules:
- `values` contains n integers, 0 <= n <= 20000.
- Every value and `k` is a 20-bit nonnegative integer: 0 <= values[i] < 2**20 and 0 <= k < 2**20.
- Pairs are unordered and use i < j.
- The lexicographic tiebreak applies only to index pairs, not to values.
- The solution must handle the largest inputs in about one second.

Worked example:
    values = [1, 1, 1]
    k = 0
    pairs: (0, 1) xor 0, (0, 2) xor 0, (1, 2) xor 0
    return (0, 3, (0, 1))
'''

ENTRY = "min_xor_pair_count_under_lex_limit"


def brute(values, k):
    n = len(values)
    best = None
    count = 0
    first = None
    for i in range(n):
        vi = values[i]
        for j in range(i + 1, n):
            x = vi ^ values[j]
            if x <= k:
                if best is None or x < best:
                    best = x
                    count = 1
                    first = (i, j)
                elif x == best:
                    count += 1
    if best is None:
        return (None, 0, None)
    return (best, count, first)


def gen_small(rng):
    fixed = [
        ([], 0),
        ([5], 10),
        ([5], 0),
        ([1, 1], 0),
        ([1, 2], 3),
        ([1, 2], 2),
        ([3, 3, 3], 0),
        ([0, 0, 0, 0], 0),
        ([7, 7, 8], 1),
        ([0, 1, 2, 3], 3),
        ([5, 5, 10], 5),
        ([15, 15, 15, 15], 0),
        ([2**20 - 1, 2**20 - 1], 2**20 - 1),
        ([2**20 - 1, 0], 2**20 - 1),
        ([2**20 - 1, 1], 2**20 - 2),
        ([8, 4, 2, 1], 0),
        ([9, 9, 1], 8),
        ([6, 3, 5], 7),
        ([10, 10, 20], 10),
        ([0, 0, 1], 1),
        ([1, 2, 4, 8], 15),
        ([5, 6, 7, 8], 3),
        ([12, 12, 12], 0),
        ([2**20 - 1, 2**20 - 2], 1),
        ([2**20 - 1, 2**20 - 3], 2),
    ]
    out = list(fixed)
    for _ in range(12):
        n = rng.randint(0, 6)
        values = [rng.randint(0, 15) for _ in range(n)]
        k = rng.randint(0, 15)
        out.append((values, k))
    return out


def gen_large(rng):
    out = []
    for _ in range(3):
        n = 20000
        values = [rng.randrange(1 << 20) for _ in range(n)]
        k = rng.randrange(1 << 20)
        out.append((values, k))
    return out
