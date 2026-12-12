import math

SPEC = '''
lexicographically_kth_coprime_pair_digit_budget(N, B, k)

Consider integer pairs (a, b) with 1 <= a < b <= N. Order pairs lexicographically by (a, b). A pair is valid when:
- gcd(a, b) == 1, and
- digit_xor(a, b) <= B, where digit_xor(a, b) is the XOR of the decimal representations of a and b interpreted as integers, equivalently a XOR b.

Return the kth valid pair in lexicographic order, or None if fewer than k valid pairs exist.

Input limits: 1 <= N <= 60000, 0 <= B <= 511, 1 <= k <= 1000000000. The solution must handle the largest sizes in about a second.

Worked example:
lexicographically_kth_coprime_pair_digit_budget(10, 3, 1) == (1, 2)
lexicographically_kth_coprime_pair_digit_budget(5, 0, 1) == None
'''

ENTRY = "lexicographically_kth_coprime_pair_digit_budget"

def brute(N, B, k):
    pairs = []
    for a in range(1, N):
        for b in range(a + 1, N + 1):
            if math.gcd(a, b) != 1:
                continue
            if (a ^ b) > B:
                continue
            pairs.append((a, b))
            if len(pairs) == k:
                return pairs[-1]
    if len(pairs) >= k:
        return pairs[k - 1]
    return None

def gen_small(rng):
    return [
        (1, 0, 1),
        (2, 0, 1),
        (2, 3, 1),
        (3, 0, 1),
        (3, 2, 1),
        (4, 1, 1),
        (4, 1, 2),
        (5, 2, 1),
        (5, 2, 2),
        (5, 2, 3),
        (5, 2, 4),
        (6, 3, 1),
        (6, 3, 5),
        (6, 3, 6),
        (7, 5, 1),
        (7, 5, 2),
        (8, 7, 1),
        (8, 7, 2),
        (8, 7, 3),
        (9, 15, 1),
        (9, 15, 2),
        (9, 15, 3),
        (10, 3, 1),
        (10, 3, 2),
        (10, 3, 3),
        (11, 7, 1),
        (12, 15, 1),
        (12, 15, 2),
        (12, 15, 3),
        (12, 15, 4),
        (13, 31, 5),
    ]

def gen_large(rng):
    return [
        (60000, 511, 100000),
        (50000, 255, 50000),
        (60000, 127, 200000),
    ]
