import itertools

SPEC = '''
Define monotone_grid_no_adjacent_turns(n, m) -> int.

A monotone path from (0, 0) to (n, m) uses exactly n right steps (R) and m up steps (U).
A turn is a change from R to U or from U to R. Two turns are consecutive when the run
between them has length exactly 1. A path is valid iff it contains no such pair of
consecutive turns; equivalently, every maximal run that is neither the first nor the
last run has length at least 2. The first and last runs may have length 1.

Return the number of valid paths modulo 1_000_000_007.

Input limits: 0 <= n, m <= 500. The solution must handle the largest sizes in about a second.

Worked example:
monotone_grid_no_adjacent_turns(2, 2) == 4
'''

ENTRY = "monotone_grid_no_adjacent_turns"

def brute(n, m):
    if n < 0 or m < 0:
        raise ValueError("n and m must be nonnegative")
    total = n + m
    count = 0
    for r_positions in itertools.combinations(range(total), n):
        r_set = set(r_positions)
        seq = ['R' if i in r_set else 'U' for i in range(total)]
        if not seq:
            return 1
        runs = []
        cur = seq[0]
        length = 1
        for ch in seq[1:]:
            if ch == cur:
                length += 1
            else:
                runs.append((cur, length))
                cur = ch
                length = 1
        runs.append((cur, length))
        valid = True
        for idx in range(1, len(runs) - 1):
            if runs[idx][1] == 1:
                valid = False
                break
        if valid:
            count += 1
    return count % 1_000_000_007

def gen_small(rng):
    return [
        (0, 0), (1, 0), (0, 1), (1, 1), (2, 0), (0, 2), (2, 1), (1, 2),
        (2, 2), (3, 0), (0, 3), (3, 1), (1, 3), (2, 3), (3, 2), (4, 1),
        (1, 4), (2, 4), (4, 2), (3, 3), (4, 3), (3, 4), (5, 1), (1, 5),
        (5, 2), (2, 5), (4, 4), (5, 3), (3, 5), (5, 4), (4, 5), (6, 1),
        (1, 6),
    ]

def gen_large(rng):
    return [(500, 500), (500, 200), (200, 500)]
