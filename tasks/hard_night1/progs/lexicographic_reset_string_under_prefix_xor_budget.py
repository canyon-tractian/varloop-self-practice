import itertools


SPEC = '''
lexicographic_reset_string_under_prefix_xor_budget(n, m, M, F, B)

Construct a lexicographically smallest binary string s of length n over {'0', '1'} satisfying the following rules.

For i = 1..n, let p_i be the xor of the last min(m, i) bits of s[1:i], i.e. the bits s_{max(1, i-m+1)} ... s_i, with missing earlier bits treated as 0. Let q_i = p_i mod M.

Rules:
- q_i != F for every i = 1..n.
- A reset is an index i = 1..n for which q_i == 0. The number of resets in s must be at most B.
- Return the lexicographically smallest binary string s of length n satisfying the rules, using '0' < '1'. If no such string exists, return None.

Input limits:
- n is an integer with 0 <= n <= 30000.
- m is an integer with 1 <= m <= 4.
- M is a power of two with 1 <= M <= 16.
- F is an integer with 0 <= F < M.
- B is an integer with 0 <= B <= 2.
- The solution must handle the largest sizes in about a second.

Worked example:
lexicographic_reset_string_under_prefix_xor_budget(4, 2, 2, 0, 1) returns '1010'.
Here p_1=1, p_2=1, p_3=1, p_4=1, so q_i=1 != 0 for all i and there are 0 resets. The lexicographically smallest valid string is '1010'.
'''

ENTRY = "lexicographic_reset_string_under_prefix_xor_budget"


def brute(n, m, M, F, B):
    import itertools

    if n == 0:
        return ''

    best = None
    for bits in itertools.product('01', repeat=n):
        s = ''.join(bits)
        resets = 0
        ok = True
        for i in range(1, n + 1):
            start = max(0, i - m)
            p = 0
            for j in range(start, i):
                if s[j] == '1':
                    p ^= 1
            q = p % M
            if q == F:
                ok = False
                break
            if q == 0:
                resets += 1
                if resets > B:
                    ok = False
                    break
        if ok and (best is None or s < best):
            best = s
    return best


def gen_small(rng):
    return [
        (0, 1, 2, 0, 0),
        (0, 3, 4, 3, 2),
        (1, 1, 2, 0, 0),
        (1, 1, 2, 1, 0),
        (1, 2, 4, 2, 0),
        (1, 2, 4, 0, 1),
        (2, 1, 2, 0, 0),
        (2, 1, 2, 1, 1),
        (2, 2, 2, 0, 0),
        (2, 2, 4, 1, 0),
        (3, 2, 2, 0, 1),
        (3, 2, 4, 3, 0),
        (3, 3, 4, 0, 1),
        (4, 2, 2, 0, 2),
        (4, 3, 4, 2, 1),
        (5, 2, 4, 3, 0),
        (5, 3, 2, 0, 1),
        (6, 2, 2, 1, 2),
        (6, 3, 4, 0, 2),
        (7, 2, 4, 1, 1),
        (7, 3, 4, 3, 2),
        (8, 2, 2, 0, 2),
        (8, 3, 4, 2, 1),
        (9, 2, 4, 1, 2),
        (9, 3, 2, 0, 1),
        (10, 2, 2, 0, 2),
        (10, 3, 4, 3, 2),
        (10, 4, 4, 3, 1),
        (2, 4, 16, 15, 0),
        (5, 4, 16, 7, 0),
    ]


def gen_large(rng):
    return [
        (30000, 4, 2, 0, 1),
        (25000, 4, 4, 3, 2),
        (20000, 4, 8, 5, 1),
    ]
