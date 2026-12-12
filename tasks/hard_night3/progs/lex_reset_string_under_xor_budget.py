import random
import itertools

SPEC = '''
lex_reset_string_under_xor_budget(n, positions, budget)

Count strings s_1 s_2 ... s_n over the alphabet {0, 1, 2, 3} such that:

1. For every prescribed 1-based position i in positions (2 <= i <= n), the string performs a lexicographic reset at i: s_i < s_{i-1}.
2. The final xor of all symbols, s_1 ^ s_2 ^ ... ^ s_n, is at most budget.

Return the number of such strings as an integer.

Input limits:
- 1 <= n <= 200
- positions is a list of distinct 1-based indices, each in [2, n]
- 0 <= budget <= 15
- The solution must handle the largest sizes in about one second.

Worked example:
lex_reset_string_under_xor_budget(2, [2], 1) == 2
The valid strings are (1, 0) and (3, 2).
'''

ENTRY = "lex_reset_string_under_xor_budget"

def brute(n, positions, budget):
    pos = set(positions)
    total = 0
    for s in itertools.product(range(4), repeat=n):
        ok = True
        for i in pos:
            if s[i - 1] >= s[i - 2]:
                ok = False
                break
        if not ok:
            continue
        x = 0
        for v in s:
            x ^= v
        if x <= budget:
            total += 1
    return total

def gen_small(rng):
    return [
        (1, [], 0),
        (1, [], 15),
        (2, [], 0),
        (2, [], 1),
        (2, [2], 0),
        (2, [2], 1),
        (2, [2], 15),
        (2, [2], 2),
        (3, [2], 0),
        (3, [2], 1),
        (3, [2], 15),
        (3, [2, 3], 1),
        (3, [2, 3], 15),
        (3, [3], 2),
        (4, [2], 2),
        (4, [3], 1),
        (4, [2, 4], 3),
        (4, [2, 4], 0),
        (4, [2, 3, 4], 15),
        (5, [], 0),
        (5, [], 15),
        (5, [2, 4], 5),
        (5, [2, 5], 15),
        (5, [3], 0),
        (5, [2, 3, 4, 5], 7),
        (5, [2, 3, 4, 5], 0),
    ]

def gen_large(rng):
    def random_positions(count):
        return sorted(rng.sample(list(range(2, 201)), count))

    return [
        (200, random_positions(28), rng.randint(0, 15)),
        (200, random_positions(45), rng.randint(0, 15)),
        (200, random_positions(12), rng.randint(0, 15)),
    ]
