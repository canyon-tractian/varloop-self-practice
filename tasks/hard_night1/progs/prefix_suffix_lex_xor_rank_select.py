SPEC = '''
prefix_suffix_lex_xor_rank_select(a, b, limit)

Given two integer arrays a and b and a nonnegative integer limit, consider every ordered pair (i, j) with 0 <= i < len(a) and 0 <= j < len(b). Define the symmetric xor difference of the pair as a[i] ^ b[j]. Return the lexicographically smallest pair (i, j) such that a[i] ^ b[j] < limit. Lexicographic order compares i first, then j. If no pair satisfies the condition, return None.

Rules:
- a and b are lists of integers.
- Every value in a and b is between 0 and 2**31 - 1 inclusive.
- limit is between 0 and 2**31 inclusive.
- len(a) and len(b) are at most 30000.
- The comparison is strict: xor difference must be strictly below limit.
- The solution must handle the largest sizes in about one second.

Worked example:
prefix_suffix_lex_xor_rank_select([1, 2, 3], [3, 2, 1], 2)
returns (0, 2), because 1 ^ 1 = 0 < 2, while for i = 0 the earlier j values give 1 ^ 3 = 2 and 1 ^ 2 = 3, neither strictly below 2.
'''

ENTRY = "prefix_suffix_lex_xor_rank_select"

def brute(a, b, limit):
    for i in range(len(a)):
        ai = a[i]
        for j in range(len(b)):
            if (ai ^ b[j]) < limit:
                return (i, j)
    return None

def gen_small(rng):
    return [
        ([], [], 0),
        ([], [1, 2], 10),
        ([1, 2], [], 10),
        ([0], [0], 1),
        ([0], [0], 0),
        ([5], [5], 1),
        ([5], [6], 1),
        ([1], [2], 4),
        ([1], [3], 2),
        ([7], [7], 8),
        ([7], [8], 2),
        ([0, 5], [5, 0], 1),
        ([1, 2], [2, 1], 2),
        ([3, 1], [1, 3], 2),
        ([1, 2, 3], [3, 2, 1], 2),
        ([2, 1], [1, 2], 2),
        ([1, 1], [1, 1], 1),
        ([1, 2], [1, 2], 3),
        ([5, 5], [5, 5], 1),
        ([5, 5], [6, 6], 1),
        ([0, 2147483647], [2147483647, 0], 2147483648),
        ([2147483647], [2147483647], 1),
        ([2147483647], [0], 2147483648),
        ([1, 2, 3, 4], [4, 3, 2, 1], 3),
        ([9, 8, 7], [7, 8, 9], 2),
        ([3, 4, 5], [5, 4, 3], 2),
        ([6, 7], [7, 6], 2),
        ([2, 3], [3, 2], 2),
        ([4, 1], [1, 4], 2),
        ([8, 9], [9, 8], 2),
    ]

def gen_large(rng):
    n = 30000
    a = [rng.randint(0, 2**31 - 1) for _ in range(n)]
    b = [rng.randint(0, 2**31 - 1) for _ in range(n)]
    c = [rng.randint(0, 2**31 - 1) for _ in range(n)]
    d = [rng.randint(0, 2**31 - 1) for _ in range(n)]
    e = [rng.randint(0, 2**31 - 1) for _ in range(n)]
    f = [rng.randint(0, 2**31 - 1) for _ in range(n)]
    return [
        (a, b, 1000000),
        (c, d, 0),
        (e, f, 2**31),
    ]
