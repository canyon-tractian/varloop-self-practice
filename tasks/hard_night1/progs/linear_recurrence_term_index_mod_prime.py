SPEC = '''linear_recurrence_term_index_mod_prime(p, a0, a1, u, v, n)

Compute the n-th term of the order-2 linear recurrence modulo a prime.

Rules:
- p is a prime integer.
- n is a nonnegative integer.
- a0, a1, u, and v are arbitrary integers.
- Reduce a0 and a1 modulo p first.
- Define a_0 = a0 mod p and a_1 = a1 mod p.
- For k >= 2, define a_k = (u * a_{k-1} + v * a_{k-2}) mod p.
- Return a_n as a nonnegative integer modulo p.

Input size limits:
- 2 <= p <= 1000000007.
- 0 <= n <= 10^18.
- a0, a1, u, and v are arbitrary integers with absolute value at most 10^18.
- The solution must handle the largest sizes in about a second.

Worked example:
linear_recurrence_term_index_mod_prime(7, 1, 2, 3, 5, 4)
a_0 = 1, a_1 = 2
a_2 = (3*2 + 5*1) mod 7 = 4
a_3 = (3*4 + 5*2) mod 7 = 1
a_4 = (3*1 + 5*4) mod 7 = 2
Return 2.
'''

ENTRY = "linear_recurrence_term_index_mod_prime"

def brute(p, a0, a1, u, v, n):
    a0 %= p
    a1 %= p
    if n == 0:
        return a0
    if n == 1:
        return a1
    prev2, prev1 = a0, a1
    for _ in range(2, n + 1):
        cur = (u % p * prev1 + v % p * prev2) % p
        prev2, prev1 = prev1, cur
    return prev1

def gen_small(rng):
    return [
        (2, 0, 0, 0, 0, 0),
        (2, 0, 0, 0, 0, 1),
        (2, 1, 1, 1, 1, 5),
        (3, 1, 2, 3, 5, 4),
        (5, 2, 3, 4, 1, 6),
        (7, 1, 2, 3, 5, 4),
        (7, 0, 0, 1, 1, 3),
        (7, 1, 0, 1, 1, 4),
        (11, 5, 7, 2, 3, 5),
        (13, 4, 9, 5, 6, 6),
        (17, 3, 8, 2, 7, 5),
        (19, 6, 1, 4, 3, 4),
        (23, 2, 5, 6, 1, 5),
        (29, 7, 3, 2, 8, 4),
        (31, 1, 1, 1, 1, 6),
        (37, 5, 5, 3, 3, 4),
        (2, 1, 0, 1, 1, 3),
        (2, 0, 1, 1, 1, 4),
        (3, 1, 1, 0, 1, 3),
        (5, 2, 2, 1, 0, 3),
        (7, 3, 4, 0, 0, 2),
        (11, 6, 6, 2, 2, 3),
        (13, 9, 9, 5, 5, 2),
        (17, 4, 7, 3, 6, 3),
        (19, 8, 2, 7, 1, 3),
        (23, 1, 9, 4, 5, 2),
        (29, 5, 5, 6, 6, 2),
        (31, 7, 7, 1, 2, 2),
        (37, 2, 8, 5, 4, 2),
        (2, 1, 1, 1, 0, 4),
        (5, 7, 9, 3, 4, 0),
        (7, 10, 20, 6, 2, 2),
    ]

def gen_large(rng):
    return [
        (1000000007, 123456789, 987654321, 1234567891, 987654321, 10 ** 18),
        (1000000007, 555555555, 777777777, 1234567, 7654321, 10 ** 18 + 123456789),
        (1000000007, 999999999, 1, 999999937, 1000003, 10 ** 18 + 999999999),
    ]
