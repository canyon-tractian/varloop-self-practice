SPEC = '''modular_clock_xor_string_count(n, p, r, forbidden) returns the number, modulo p, of binary strings s of length n over {0,1} such that:
1. Let t_i = s_i XOR s_{i+1} for i = 1..n-1, using 1-based indexing.
2. t does not contain any forbidden substring from `forbidden`. Each forbidden pattern is a nonempty binary string of length 2 or 3.
3. The number of 1s in t is congruent to r modulo p.
Return an integer in [0, p-1].

Limits: 0 <= n <= 1_000_000; p is an odd prime <= 1_000_000_007; 0 <= r < p; `forbidden` is a list of 0 to 5 binary strings, each length 2 or 3, with no duplicates. A solution must handle n = 1_000_000, p = 1_000_000_007, r = 123456789, forbidden = ['11', '000'] in about a second.

Worked example: modular_clock_xor_string_count(3, 5, 0, ['11']) returns 2. The XOR sequence t has length 2 and cannot contain '11', so t is in {00, 01, 10}. Only t = 00 has zero 1s, and t = 00 forces s to be 000 or 111, so the count modulo 5 is 2.'''

ENTRY = "modular_clock_xor_string_count"

def brute(n, p, r, forbidden):
    total = 0
    for value in range(2 ** n):
        s = [(value >> (n - 1 - i)) & 1 for i in range(n)]
        t = [s[i] ^ s[i + 1] for i in range(n - 1)]
        t_str = ''.join(str(x) for x in t)
        ok = True
        for pattern in forbidden:
            if pattern in t_str:
                ok = False
                break
        if not ok:
            continue
        ones = sum(t)
        if ones % p == r:
            total += 1
    return total % p

def gen_small(rng):
    tuples = [
        (0, 3, 0, []),
        (0, 5, 1, ['11']),
        (1, 3, 0, []),
        (1, 7, 2, ['00']),
        (2, 3, 0, []),
        (2, 5, 1, []),
        (2, 7, 3, ['11']),
        (3, 3, 0, []),
        (3, 5, 1, ['11']),
        (3, 7, 2, ['00', '11']),
        (4, 3, 0, []),
        (4, 5, 1, ['11']),
        (4, 7, 2, ['00', '11']),
        (4, 11, 5, ['010']),
        (4, 13, 0, ['111']),
        (3, 5, 0, ['11']),
        (3, 5, 1, ['11']),
        (3, 5, 2, ['11']),
        (4, 5, 2, ['00']),
        (4, 5, 3, ['00']),
        (4, 5, 4, ['00']),
        (2, 11, 10, ['01']),
        (3, 11, 5, ['01']),
        (4, 11, 7, ['01', '10']),
        (4, 13, 6, ['001']),
        (4, 17, 8, ['101']),
        (3, 17, 9, ['000']),
        (4, 19, 10, ['011']),
        (2, 19, 5, ['11', '00']),
        (4, 23, 12, ['110']),
    ]
    return tuples

def gen_large(rng):
    return [
        (1000000, 1000000007, 123456789, ['11', '000']),
        (1000000, 1000000007, 0, ['00', '11', '010']),
        (1000000, 1000000007, 999999999, ['111']),
    ]
