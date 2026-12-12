import random
from itertools import product

SPEC = '''
Task: two_row_conflict_frequency_limit(n, k, shifts, limit)

You are given a grid schedule with n positions (columns) and two rows.
Each cell contains a value from the alphabet 0, 1, ..., k-1.
Choose row 1 as a sequence a = (a_0, ..., a_{n-1}) and row 2 as a sequence b = (b_0, ..., b_{n-1}).
At position i, compute d = (a_i - b_i) mod k.
If d is in shifts, position i is a conflict of type d. Otherwise it is not a conflict.
The shifts list contains distinct integers modulo k, each in [0, k-1].
The limit is a nonnegative integer.

Return the number of ordered pairs (a, b) of sequences length n over alphabet size k such that, for every r in shifts, the number of positions i where d = r is at most limit.
Return an exact integer, not a modulo value.
The two rows are ordered, so swapping rows counts as a different pair unless the sequences are identical.

Input size limits: 0 <= n <= 300, 1 <= k <= 6, 0 <= len(shifts) <= 3, 0 <= limit <= 3.
The solution must handle the largest sizes in about a second.

Worked example:
two_row_conflict_frequency_limit(2, 2, [1], 1) == 12
'''

ENTRY = "two_row_conflict_frequency_limit"


def brute(n, k, shifts, limit):
    shift_set = set(shifts)
    count = 0
    for a in product(range(k), repeat=n):
        for b in product(range(k), repeat=n):
            freq = {r: 0 for r in shift_set}
            ok = True
            for x, y in zip(a, b):
                d = (x - y) % k
                if d in freq:
                    freq[d] += 1
                    if freq[d] > limit:
                        ok = False
                        break
            if ok:
                count += 1
    return count


def gen_small(rng):
    tuples = [
        (0, 2, [1], 0),
        (0, 3, [0, 1], 5),
        (1, 2, [1], 0),
        (1, 2, [1], 1),
        (1, 2, [1], 2),
        (1, 3, [0], 0),
        (1, 3, [0], 1),
        (2, 2, [], 0),
        (2, 2, [1], 0),
        (2, 2, [1], 1),
        (2, 2, [1], 2),
        (2, 3, [1, 2], 1),
        (2, 3, [1, 2], 2),
        (3, 2, [1], 1),
        (3, 2, [1], 2),
        (3, 3, [1, 2], 1),
        (3, 3, [1, 2], 2),
        (4, 2, [1], 2),
        (4, 3, [1], 1),
        (4, 3, [1, 2], 1),
        (5, 2, [1], 2),
        (5, 3, [1], 2),
        (2, 4, [1, 2, 3], 1),
        (3, 4, [1, 2], 1),
        (4, 3, [1, 2], 2),
        (2, 2, [0], 0),
        (3, 2, [0], 1),
    ]
    while len(tuples) < 30:
        n = rng.randint(0, 3)
        k = rng.randint(1, 3)
        r = rng.randint(0, min(2, k))
        shifts = list(rng.sample(range(k), k=r))
        limit = rng.randint(0, 2)
        tuples.append((n, k, shifts, limit))
    return tuples


def gen_large(rng):
    return [
        (300, 6, [1, 2, 3], 3),
        (300, 5, [1, 2, 4], 2),
        (250, 6, [2, 3, 4], 3),
    ]
