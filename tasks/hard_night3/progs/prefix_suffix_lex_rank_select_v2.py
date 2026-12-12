import itertools
import random

SPEC = '''
prefix_suffix_lex_rank_select_v2(n, m, k)

Consider all strings s of length n over the digits '0'..'9'.
A deterministic digit automaton reads s left to right with state r in {0,...,m-1},
starting at r = 0 and updating r := (10*r + int(digit)) mod m.
A string is accepted iff the final state is 0.

For a string s, define carry_limit(s) as the length of the longest suffix of s
whose digits are all in {'5','6','7','8','9'}.

Rank all accepted strings by the pair (carry_limit(s), s), where s is compared
lexicographically by character order. Return the kth accepted string in that order.

Input limits: 0 <= n <= 14, 1 <= m <= 97, and 1 <= k <= (number of accepted strings).
The solution must handle the largest sizes in about one second.

Worked example:
prefix_suffix_lex_rank_select_v2(2, 3, 3) == "12"
because the accepted strings begin, in rank order, "00", "03", "12", ...
'''

ENTRY = "prefix_suffix_lex_rank_select_v2"

def brute(n, m, k):
    if n == 0:
        strings = [""]
    else:
        strings = ["".join(p) for p in itertools.product("0123456789", repeat=n)]

    def carry_limit(s):
        i = len(s)
        while i > 0 and s[i - 1] >= "5":
            i -= 1
        return len(s) - i

    def accepted(s):
        state = 0
        for ch in s:
            state = (10 * state + (ord(ch) - ord("0"))) % m
        return state == 0

    ranked = [(carry_limit(s), s) for s in strings if accepted(s)]
    ranked.sort(key=lambda item: (item[0], item[1]))
    return ranked[k - 1][1]

def gen_small(rng):
    return [
        (0, 1, 1),
        (1, 10, 1),
        (1, 3, 2),
        (1, 3, 4),
        (2, 3, 1),
        (2, 3, 2),
        (2, 3, 3),
        (2, 3, 17),
        (2, 3, 18),
        (2, 3, 26),
        (2, 3, 27),
        (2, 3, 34),
        (2, 1, 1),
        (2, 1, 100),
        (2, 2, 1),
        (3, 7, 1),
        (3, 10, 1),
        (4, 5, 1),
        (2, 5, 1),
        (1, 1, 10),
        (2, 10, 1),
        (3, 3, 1),
        (3, 3, 2),
        (4, 3, 1),
        (2, 4, 1),
        (2, 6, 1),
        (3, 2, 1),
        (1, 5, 1),
        (2, 8, 1),
        (2, 9, 1),
        (3, 11, 1),
        (2, 7, 1),
        (4, 7, 1),
    ]

def gen_large(rng):
    return [
        (12, 7, 1),
        (13, 11, 1),
        (14, 97, 1),
    ]
