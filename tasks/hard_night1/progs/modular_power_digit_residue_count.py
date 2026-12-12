import random
import math
import itertools
import collections
import string
import re
import fractions
import functools
import heapq
import bisect

SPEC = '''
modular_power_digit_residue_count(base, moduli, prefixes, max_exp)

Count ordered pairs (e, f) of integers with 0 <= e <= max_exp and 0 <= f <= max_exp such that, for every position k in range(len(moduli)), the residue r_k(e) = pow(base, e, moduli[k]) and the residue r_k(f) = pow(base, f, moduli[k]) have the same digit-prefix match status.

For each k, let d(r) be the decimal representation of the nonnegative integer r (no leading zeros). Let s_k(e) be 1 if d(r_k(e)) starts with prefixes[k], otherwise 0. Prefixes are nonempty digit strings with no leading zero unless the prefix is exactly "0"; a prefix of length greater than the number of digits of r gives s_k(e) = 0. For prefix "0", s_k(e) = 1 exactly when r_k(e) = 0.

Return the number of ordered pairs (e, f) satisfying s_k(e) == s_k(f) for all k.

Input limits: base is an integer from 0 to 1000000; moduli has length 1 to 6, each modulus is an integer from 2 to 1000000000; prefixes has the same length as moduli, each prefix is a nonempty digit string of length at most 3 with no leading zero unless it is "0"; max_exp is an integer from 0 to 150000. A solution must handle the largest sizes in about one second.

Worked example:
modular_power_digit_residue_count(2, [5, 7], ["1", "0"], 3)
For e = 0, 1, 2, 3 the residue vectors are (1, 1), (2, 2), (4, 4), (3, 1). The prefix-match vectors are (1, 0), (0, 0), (0, 0), (0, 0). The vector (1, 0) occurs once and (0, 0) occurs three times, so the number of ordered same-vector pairs is 1*1 + 3*3 = 10.
'''

ENTRY = "modular_power_digit_residue_count"

def brute(base, moduli, prefixes, max_exp):
    def match_vector(e):
        vec = []
        for m, p in zip(moduli, prefixes):
            r = pow(base, e, m)
            d = str(r)
            vec.append(1 if d.startswith(p) else 0)
        return tuple(vec)

    count = 0
    for e in range(max_exp + 1):
        ve = match_vector(e)
        for f in range(max_exp + 1):
            vf = match_vector(f)
            if ve == vf:
                count += 1
    return count

def gen_small(rng):
    cases = [
        (2, [5], ["1"], 0),
        (2, [5], ["1"], 1),
        (2, [5], ["1"], 3),
        (2, [5, 7], ["1", "0"], 3),
        (1, [3, 4], ["1", "0"], 4),
        (3, [10], ["0"], 2),
        (5, [10], ["5"], 3),
        (7, [11], ["10"], 2),
        (2, [3], ["10"], 2),
        (2, [4], ["0"], 2),
        (0, [5], ["0"], 2),
        (2, [2], ["1"], 5),
        (4, [6], ["2"], 3),
        (6, [9], ["3"], 4),
        (8, [12], ["4"], 3),
        (9, [10], ["9"], 2),
        (10, [11], ["10"], 2),
        (2, [7, 8, 9], ["1", "2", "3"], 2),
        (3, [5, 7], ["1", "2"], 2),
        (5, [6, 7], ["0", "1"], 3),
        (2, [16], ["8"], 4),
        (7, [13], ["12"], 3),
        (1, [2], ["1"], 10),
        (2, [2], ["0"], 3),
        (4, [8], ["4"], 3),
    ]
    while len(cases) < 30:
        n = rng.randint(1, 3)
        mods = []
        pref = []
        for _ in range(n):
            mods.append(rng.randint(2, 12))
            pref.append(rng.choice(["0", "1", "2", "3", "4", "5"]))
        base = rng.randint(0, 6)
        max_exp = rng.randint(0, 4)
        cases.append((base, mods, pref, max_exp))
    return cases

def gen_large(rng):
    return [
        (3, [1000003, 1000033, 1000037, 1000081, 1000091], ["1", "2", "3", "4", "5"], 150000),
        (7, [999983, 1000003, 1000037, 1000039], ["0", "1", "2", "3"], 150000),
        (11, [1000003, 1000033, 1000037], ["12", "34", "56"], 150000),
    ]
