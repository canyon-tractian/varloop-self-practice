import random
import itertools

SPEC = '''
modular_prefix_multiplicative_rank(s, m, k)

s is a nonempty digit string of length n (1 <= n <= 2000). m is an integer modulus (1 <= m <= 100). k is a 1-based rank (1 <= k <= n).

For i = 1..n define h_i as follows: h_0 = 0, and h_i = (h_{i-1} * 10 + int(s[i-1])) % m.
Let r be the kth smallest value among h_1, ..., h_n, counting ties with multiplicity.

Find the lexicographically smallest digit string t of length n such that, if h_n is the hash of s and h is the hash of s + t computed the same way, h % m == r. If no such t exists, use None.

Return the tuple (r, t).

Lexicographic order is ordinary string order over digits '0'..'9'.

Input size limits: n up to 2000, m up to 100, k up to n. A correct solution must finish all three largest test cases in about one second.

Worked example:
modular_prefix_multiplicative_rank('12', 10, 1)
h_1 = 1, h_2 = 2, so r = 1. The lexicographically smallest length-2 suffix t making hash('12' + t) % 10 == 1 is '01', because the final hash digit must be 1.
Return (1, '01').
'''

ENTRY = "modular_prefix_multiplicative_rank"

def brute(s, m, k):
    n = len(s)
    if not (1 <= k <= n):
        raise ValueError("k out of range")
    if m < 1:
        raise ValueError("m must be positive")
    h = [0] * (n + 1)
    for i, ch in enumerate(s, start=1):
        h[i] = (h[i - 1] * 10 + int(ch)) % m
    r = sorted(h[1:])[k - 1]
    for tup in itertools.product("0123456789", repeat=n):
        t = "".join(tup)
        hh = h[n]
        for ch in t:
            hh = (hh * 10 + int(ch)) % m
        if hh == r:
            return (r, t)
    return (r, None)

def gen_small(rng):
    return [
        ("0", 1, 1),
        ("9", 10, 1),
        ("5", 10, 1),
        ("12", 10, 1),
        ("12", 10, 2),
        ("11", 1, 1),
        ("11", 1, 2),
        ("123", 7, 1),
        ("123", 7, 2),
        ("123", 7, 3),
        ("999", 10, 1),
        ("999", 10, 3),
        ("000", 5, 1),
        ("000", 5, 3),
        ("777", 3, 2),
        ("1234", 10, 1),
        ("1234", 10, 4),
        ("1234", 13, 2),
        ("1234", 13, 3),
        ("2024", 100, 2),
        ("2024", 100, 4),
        ("555", 10, 2),
        ("888", 8, 1),
        ("888", 8, 3),
        ("123", 1, 2),
        ("9", 2, 1),
        ("1", 2, 1),
        ("10", 10, 1),
        ("10", 10, 2),
        ("20", 10, 1),
    ]

def gen_large(rng):
    cases = []
    for _ in range(3):
        s = "".join(rng.choice("0123456789") for _ in range(2000))
        k = rng.randint(1, 2000)
        cases.append((s, 100, k))
    return cases
