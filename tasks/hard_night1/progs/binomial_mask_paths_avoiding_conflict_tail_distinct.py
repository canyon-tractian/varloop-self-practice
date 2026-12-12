import random
import itertools

SPEC = """
binomial_mask_paths_avoiding_conflict_tail_distinct(n, w, forbidden, tail_len, tail_forbidden)

Count monotone paths on a width-w grid that avoid multiple simultaneously shifted forbidden patterns.

Rules:
- The grid has n down steps and w - 1 right steps, so a path has N = n + w - 1 steps.
- Encode a path as a binary string of length N: D = '0', R = '1'.
- `forbidden` is a list of at most 6 binary strings, each of length 1 to 4. A path is invalid if any forbidden string occurs anywhere in the path encoding, at any shift.
- `tail_len` is an integer from 0 to 4. The last `tail_len` bits of the path encoding are the tail. If `tail_len` is 0, there is no tail constraint. Otherwise the tail must not equal any string in `tail_forbidden`.
- `tail_forbidden` is a list of at most 6 binary strings, each of length exactly `tail_len`; it is empty when `tail_len` is 0.
- Return the number of valid paths as a Python integer.

Input size limits:
- 0 <= n <= 80, 1 <= w <= 80.
- 0 <= tail_len <= 4.
- len(forbidden) <= 6, len(tail_forbidden) <= 6.
- Every forbidden pattern has length 1 to 4.
- The largest cases have n = 80, w = 80 and must be solved in about one second total.

Worked example:
binomial_mask_paths_avoiding_conflict_tail_distinct(2, 2, [], 0, []) == 3
"""

ENTRY = "binomial_mask_paths_avoiding_conflict_tail_distinct"


def brute(n, w, forbidden, tail_len, tail_forbidden):
    N = n + (w - 1)
    right_count = w - 1
    count = 0
    for positions in itertools.combinations(range(N), right_count):
        bits = ['0'] * N
        for p in positions:
            bits[p] = '1'
        s = ''.join(bits)
        valid = True
        for pat in forbidden:
            if pat in s:
                valid = False
                break
        if not valid:
            continue
        if tail_len:
            tail = s[-tail_len:]
            if tail in tail_forbidden:
                continue
        count += 1
    return count


def gen_small(rng):
    return [
        (0, 1, [], 0, []),
        (1, 1, [], 0, []),
        (0, 3, [], 0, []),
        (3, 1, [], 0, []),
        (2, 2, [], 0, []),
        (2, 2, ['11'], 0, []),
        (2, 2, ['00'], 0, []),
        (1, 2, [], 1, ['1']),
        (1, 2, [], 1, ['0']),
        (2, 2, [], 2, ['00']),
        (2, 2, [], 2, ['10']),
        (2, 2, [], 2, ['01']),
        (2, 2, [], 2, ['11']),
        (3, 2, [], 0, []),
        (3, 2, ['000'], 0, []),
        (3, 2, ['1'], 0, []),
        (2, 3, [], 0, []),
        (2, 3, ['11'], 0, []),
        (2, 3, ['00'], 0, []),
        (2, 3, [], 1, ['0']),
        (2, 3, [], 1, ['1']),
        (3, 3, [], 2, ['00']),
        (1, 1, ['0'], 0, []),
        (1, 1, ['1'], 0, []),
        (0, 2, ['1'], 0, []),
        (0, 2, ['0'], 0, []),
        (2, 1, ['0'], 0, []),
        (2, 1, ['1'], 0, []),
        (3, 2, ['00'], 1, ['0']),
        (2, 2, ['01'], 0, []),
    ]


def gen_large(rng):
    return [
        (80, 80, ['1111', '0000'], 2, ['11']),
        (80, 80, ['1010'], 3, ['010', '101']),
        (80, 80, ['111', '000'], 4, ['0000', '1111']),
    ]
