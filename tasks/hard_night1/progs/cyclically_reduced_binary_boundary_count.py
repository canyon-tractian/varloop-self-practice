import random

SPEC = '''
cyclically_reduced_binary_boundary_count(n, forbidden, target_parity, p)

Count binary circular strings of length n over the cyclic alphabet {0, 1} that avoid the given forbidden adjacent ordered pairs and satisfy a parity-weighted carry constraint, modulo an odd prime p.

Signature:
    cyclically_reduced_binary_boundary_count(n, forbidden, target_parity, p)

Arguments:
    n: integer length of the circular binary string. 0 <= n <= 10^9.
    forbidden: list of strings, each of length 2 over {'0', '1'}, with no duplicates. These are forbidden adjacent ordered pairs in the cyclic sense.
    target_parity: integer 0 or 1.
    p: odd prime modulus, 3 <= p <= 10^9 + 7.

Return value:
    A nonnegative integer modulo p: the number of valid circular binary strings of length n, reduced modulo p.

Rules:
    Indices are modulo n. For n = 0 there are no positions and no adjacent pairs. For n = 1 the adjacent pair is (s[0], s[0]) and is checked once.
    A string s = s[0]...s[n-1] is valid only if, for every i in 0..n-1, the ordered pair (s[i], s[(i+1) mod n]) is not in forbidden.
    Define r[i] = s[(i-1) mod n]. Add s and r as little-endian n-bit numbers with initial carry c[0] = 0. For i = 0..n-1, compute total = s[i] + r[i] + c[i]; the carry out c[i+1] is 1 if total >= 2, otherwise 0. The output bit is ignored. Let C = sum_{i=0}^{n-1} c[i+1], i.e. the number of carries generated during the addition, including the final carry c[n].
    The carry constraint is C mod 2 == target_parity.
    Count all valid strings and return count % p.

Input limits:
    n may be as large as 10^9. forbidden has at most 4 entries. p is an odd prime up to 10^9 + 7. The solution must handle the largest sizes in about one second.

Worked example:
    cyclically_reduced_binary_boundary_count(2, [], 0, 5) == 4
    The four strings 00, 01, 10, and 11 all have even carry count C, so the answer modulo 5 is 4.
'''

ENTRY = "cyclically_reduced_binary_boundary_count"

def brute(n, forbidden, target_parity, p):
    forbidden_set = set(forbidden)
    count = 0
    for mask in range(1 << n):
        s = [(mask >> i) & 1 for i in range(n)]
        ok = True
        if n > 0:
            for i in range(n):
                pair = str(s[i]) + str(s[(i + 1) % n])
                if pair in forbidden_set:
                    ok = False
                    break
        if not ok:
            continue
        c = 0
        carry_sum = 0
        for i in range(n):
            r = s[(i - 1) % n] if n > 0 else 0
            total = s[i] + r + c
            c_next = 1 if total >= 2 else 0
            carry_sum += c_next
            c = c_next
        if (carry_sum % 2) != target_parity:
            continue
        count += 1
    return count % p

def gen_small(rng):
    return [
        (0, [], 0, 3),
        (0, [], 1, 3),
        (0, ['00'], 0, 5),
        (1, [], 0, 3),
        (1, [], 1, 3),
        (1, ['00'], 0, 5),
        (1, ['11'], 1, 7),
        (1, ['00', '11'], 0, 5),
        (2, [], 0, 5),
        (2, [], 1, 5),
        (2, ['00'], 0, 5),
        (2, ['11'], 0, 7),
        (2, ['01', '10'], 0, 5),
        (2, ['00', '11'], 1, 3),
        (3, [], 0, 5),
        (3, [], 1, 5),
        (3, ['00'], 0, 7),
        (3, ['11'], 1, 5),
        (3, ['01'], 0, 3),
        (4, [], 0, 3),
        (4, [], 1, 3),
        (4, ['00', '11'], 0, 5),
        (4, ['01', '10'], 1, 7),
        (5, [], 0, 5),
        (5, [], 1, 5),
        (5, ['00', '11'], 1, 7),
        (6, [], 0, 3),
        (6, [], 1, 3),
        (6, ['00', '01', '10', '11'], 0, 5),
        (6, ['00'], 1, 11),
    ]

def gen_large(rng):
    return [
        (10 ** 9, [], 0, 1000000007),
        (10 ** 9, ['00'], 1, 998244353),
        (10 ** 9, ['11', '01'], 0, 1000003),
    ]
