SPEC = '''
Task: count_sequences_with_prefix_xor_cap(n, s, budget)

Count length-n sequences over the alphabet {0, 1, ..., s-1} such that, for every prefix length k = 1..n, the xor of the first k symbols is at most `budget`.

Return the number of such sequences modulo 1000000007.

Rules:
- n is a nonnegative integer, 0 <= n <= 50000.
- s is an integer alphabet size, 1 <= s <= 256.
- budget is a nonnegative integer, 0 <= budget <= 127.
- The empty sequence has count 1.
- Symbols are exactly 0 through s-1.
- The prefix xor of a prefix is the bitwise xor of its symbols.
- The solution must handle the largest sizes in about one second.

Worked example:
count_sequences_with_prefix_xor_cap(2, 3, 1) == 4
'''

ENTRY = "count_sequences_with_prefix_xor_cap"

def brute(n, s, budget):
    MOD = 1000000007
    if n == 0:
        return 1
    count = 0

    def rec(pos, pref):
        nonlocal count
        if pos == n:
            count += 1
            return
        for a in range(s):
            np = pref ^ a
            if np <= budget:
                rec(pos + 1, np)

    rec(0, 0)
    return count % MOD

def gen_small(rng):
    return [
        (0, 1, 0),
        (0, 5, 10),
        (1, 1, 0),
        (1, 2, 0),
        (1, 3, 5),
        (2, 2, 1),
        (2, 3, 1),
        (2, 4, 2),
        (3, 2, 3),
        (3, 3, 2),
        (4, 2, 4),
        (4, 3, 1),
        (2, 5, 0),
        (3, 4, 3),
        (1, 4, 0),
        (2, 1, 0),
        (3, 1, 0),
        (2, 2, 0),
        (3, 2, 0),
        (4, 2, 0),
        (2, 3, 5),
        (3, 3, 7),
        (4, 3, 7),
        (2, 4, 7),
        (3, 4, 7),
    ]

def gen_large(rng):
    return [
        (50000, 256, 127),
        (40000, 256, 63),
        (30000, 128, 127),
    ]
