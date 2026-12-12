SPEC = r'''
Count binary strings of length n whose run-length sequence alternates between two required parities, modulo a prime.

Function signature:
alternating_run_length_count_mod_prime(n, p, first_parity, second_parity)

Rules:
- n is a positive integer, 1 <= n <= 10^18.
- p is a prime, 2 <= p <= 1000000007.
- first_parity and second_parity are 0 or 1. 0 means even, 1 means odd.
- A binary string is a sequence of n symbols from {0, 1}. Its run-length sequence is the list of lengths of maximal constant blocks.
- The i-th run, counted from 1, must have parity first_parity when i is odd and parity second_parity when i is even.
- Count distinct binary strings satisfying this condition and return the count modulo p as a nonnegative residue.
- Different starting bits give different strings even when their run-length sequences are identical.
- first_parity and second_parity may be equal.
- The solution must handle the largest allowed sizes in about one second.

Worked example:
alternating_run_length_count_mod_prime(4, 1000000007, 1, 0) returns 2.
'''

ENTRY = "alternating_run_length_count_mod_prime"

def brute(n, p, first_parity, second_parity):
    count = 0
    for mask in range(1 << n):
        s = ''.join('1' if (mask >> i) & 1 else '0' for i in range(n))
        i = 0
        run_index = 1
        ok = True
        while i < n:
            j = i + 1
            while j < n and s[j] == s[i]:
                j += 1
            length = j - i
            required = first_parity if run_index % 2 == 1 else second_parity
            if length % 2 != required:
                ok = False
                break
            run_index += 1
            i = j
        if ok:
            count += 1
    return count % p

def gen_small(rng):
    return [
        (1, 1000000007, 1, 0),
        (1, 1000000007, 0, 1),
        (1, 1000000007, 1, 1),
        (1, 1000000007, 0, 0),
        (2, 1000000007, 1, 0),
        (2, 1000000007, 0, 1),
        (2, 1000000007, 1, 1),
        (2, 1000000007, 0, 0),
        (3, 1000000007, 1, 0),
        (3, 1000000007, 0, 1),
        (3, 1000000007, 1, 1),
        (3, 1000000007, 0, 0),
        (4, 1000000007, 1, 0),
        (4, 1000000007, 0, 1),
        (4, 1000000007, 1, 1),
        (4, 1000000007, 0, 0),
        (5, 1000000007, 1, 0),
        (5, 1000000007, 0, 1),
        (5, 1000000007, 1, 1),
        (5, 1000000007, 0, 0),
        (6, 1000000007, 1, 0),
        (6, 1000000007, 0, 1),
        (6, 1000000007, 1, 1),
        (6, 1000000007, 0, 0),
        (7, 1000000007, 1, 0),
        (7, 1000000007, 0, 1),
        (7, 1000000007, 1, 1),
        (7, 1000000007, 0, 0),
        (8, 1000000007, 1, 0),
        (8, 1000000007, 0, 1),
        (8, 1000000007, 1, 1),
        (8, 1000000007, 0, 0),
        (9, 1000000007, 1, 0),
        (9, 1000000007, 0, 1),
        (9, 1000000007, 1, 1),
        (9, 1000000007, 0, 0),
        (10, 1000000007, 1, 0),
        (10, 1000000007, 0, 1),
        (10, 1000000007, 1, 1),
        (10, 1000000007, 0, 0),
        (11, 1000000007, 1, 0),
        (11, 1000000007, 0, 1),
        (11, 1000000007, 1, 1),
        (11, 1000000007, 0, 0),
        (12, 1000000007, 1, 0),
        (12, 1000000007, 0, 1),
        (12, 1000000007, 1, 1),
        (12, 1000000007, 0, 0),
        (5, 2, 1, 0),
        (6, 3, 0, 1),
        (7, 5, 1, 1),
        (8, 7, 0, 0),
        (9, 11, 1, 0),
        (10, 13, 0, 1),
        (11, 17, 1, 1),
        (12, 19, 0, 0),
    ]

def gen_large(rng):
    return [
        (10 ** 18, 1000000007, 1, 0),
        (10 ** 18, 1000000007, 0, 1),
        (10 ** 18, 1000000007, 1, 1),
    ]
