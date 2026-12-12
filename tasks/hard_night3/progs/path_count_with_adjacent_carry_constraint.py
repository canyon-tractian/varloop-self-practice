import random
import itertools

SPEC = '''
path_count_with_adjacent_carry_constraint(n, m, forbidden, max_vertical_run)

Count monotone lattice paths from (0, 0) to (n, m) using steps R = (1, 0) and U = (0, 1).
Assign digit 4 to every R step and digit 7 to every U step. The path word is the sequence of digits in the order the steps are taken.
An adjacent digit transition is an ordered pair of consecutive digits in the path word. A transition is a carry pattern when the two digits sum to at least 10.
The path is valid iff:
  1. no adjacent digit transition is present in `forbidden`; and
  2. every maximal run of consecutive U steps has length at most `max_vertical_run`.
Return the number of valid paths as a Python integer.

Limits: 0 <= n, m <= 150; 1 <= max_vertical_run <= max(1, m); `forbidden` has at most 4 pairs of digits 0-9. The largest inputs must be handled in about one second.

Worked example:
path_count_with_adjacent_carry_constraint(1, 1, [(4, 7)], 1)
returns 1, because the two paths are R then U (word 4,7, forbidden transition) and U then R (word 7,4, valid).
'''

ENTRY = "path_count_with_adjacent_carry_constraint"


def brute(n, m, forbidden, max_vertical_run):
    forbidden_set = set(tuple(p) for p in forbidden)
    total = 0
    length = n + m
    for u_positions in itertools.combinations(range(length), m):
        word = [4] * length
        for pos in u_positions:
            word[pos] = 7
        ok = True
        for i in range(length - 1):
            if (word[i], word[i + 1]) in forbidden_set:
                ok = False
                break
        if not ok:
            continue
        run = 0
        for digit in word:
            if digit == 7:
                run += 1
                if run > max_vertical_run:
                    ok = False
                    break
            else:
                run = 0
        if ok:
            total += 1
    return total


def gen_small(rng):
    return [
        (0, 0, [], 1),
        (0, 1, [], 1),
        (1, 0, [], 1),
        (0, 2, [], 1),
        (0, 2, [], 2),
        (2, 0, [], 1),
        (1, 1, [], 1),
        (1, 1, [(4, 7)], 1),
        (1, 1, [(7, 4)], 1),
        (1, 1, [(4, 7), (7, 4)], 1),
        (1, 1, [(4, 4)], 1),
        (2, 1, [], 1),
        (2, 1, [(4, 4)], 1),
        (2, 1, [(7, 7)], 1),
        (2, 2, [], 2),
        (2, 2, [(4, 7)], 2),
        (2, 2, [(7, 4), (7, 7)], 1),
        (2, 2, [(4, 7), (7, 4), (7, 7)], 1),
        (3, 1, [], 1),
        (3, 1, [(4, 4)], 1),
        (3, 2, [], 2),
        (3, 2, [(4, 7), (7, 4)], 2),
        (3, 2, [(7, 7)], 1),
        (4, 1, [], 1),
        (4, 2, [(4, 4), (4, 7)], 2),
        (2, 3, [(7, 4)], 2),
        (1, 3, [(7, 7)], 3),
        (2, 2, [(4, 4), (4, 7), (7, 4), (7, 7)], 2),
        (3, 3, [], 3),
        (3, 3, [(4, 7), (7, 4), (7, 7)], 2),
    ]


def gen_large(rng):
    return [
        (140, 140, [(4, 7), (7, 7)], 2),
        (150, 120, [(7, 4)], 3),
        (130, 150, [(4, 7), (7, 4), (7, 7)], 1),
    ]
