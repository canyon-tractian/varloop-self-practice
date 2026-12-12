import random

SPEC = '''
Count binary strings of length n whose prefix XORs never exceed a cap and whose reset count is at most r, returning the count modulo a large prime.

Signature: prefix_xor_rank_count_under_reset_limit(n, cap, r, mod)

Definitions:
- A binary string is a sequence s_1...s_n of bits in {0, 1}.
- For each prefix i (1-based), let p_i be the XOR of the 1-based indices j <= i for which s_j = 1. The empty XOR is 0.
- A reset occurs at position i if s_i = 1 and p_i = 0. reset_count is the number of reset positions.
- The string is valid if p_i <= cap for every i = 1..n and reset_count <= r.
- Return the number of valid strings modulo mod.

Limits: 0 <= n <= 3000, 0 <= cap <= 2047, 0 <= r <= 5, and mod is a prime given by the caller. The solution must handle the largest limits in about a second.

Worked example: prefix_xor_rank_count_under_reset_limit(2, 1, 0, 1000000007) == 2. The valid strings are "00" and "10".
'''

ENTRY = "prefix_xor_rank_count_under_reset_limit"


def brute(n, cap, r, mod):
    count = 0
    for mask in range(1 << n):
        p = 0
        resets = 0
        ok = True
        for i in range(1, n + 1):
            b = (mask >> (i - 1)) & 1
            if b:
                p = p ^ i
                if p == 0:
                    resets += 1
            if p > cap:
                ok = False
                break
        if ok and resets <= r:
            count = (count + 1) % mod
    return count


def gen_small(rng):
    tuples = [
        (0, 0, 0, 1000000007),
        (0, 5, 2, 1000000007),
        (1, 0, 0, 1000000007),
        (1, 1, 0, 1000000007),
        (1, 1, 1, 1000000007),
        (2, 0, 0, 1000000007),
        (2, 1, 0, 1000000007),
        (2, 1, 1, 1000000007),
        (2, 3, 1, 1000000007),
        (3, 1, 0, 1000000007),
        (3, 2, 1, 1000000007),
        (3, 3, 2, 1000000007),
        (4, 3, 1, 1000000007),
        (4, 7, 2, 1000000007),
        (5, 5, 2, 1000000007),
        (6, 7, 3, 1000000007),
        (7, 15, 2, 1000000007),
        (8, 15, 4, 1000000007),
        (9, 31, 3, 1000000007),
        (10, 31, 5, 1000000007),
        (11, 63, 4, 1000000007),
        (12, 63, 5, 1000000007),
        (3, 0, 5, 1000000007),
        (5, 0, 0, 1000000007),
        (6, 1, 5, 1000000007),
    ]
    return tuples


def gen_large(rng):
    return [
        (3000, 2047, 5, 1000000007),
        (2500, 1023, 4, 1000000007),
        (2000, 511, 3, 1000000007),
    ]
