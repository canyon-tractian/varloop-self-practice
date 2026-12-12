SPEC = '''
Task: count positive integers below a large limit whose alternating decimal signed sum is divisible by a given prime.

Function signature:
    alternating_subtraction_count_mod_prime(limit: int, prime: int) -> int

Definition:
    Let the decimal representation of n, without leading zeros, be d_0 d_1 ... d_{m-1},
    where d_0 is the most significant digit and d_{m-1} is the least significant digit.
    Define the alternating decimal signed sum as
        A(n) = d_0 - d_1 + d_2 - d_3 + ... + (-1)^(m-1) * d_{m-1}.
    Return the number of integers n such that 1 <= n < limit and A(n) % prime == 0.
    Divisibility of a negative A(n) is determined by the usual modulo test A(n) % prime == 0.

Input limits:
    limit is an integer with 0 <= limit <= 10^18.
    prime is a prime integer with 2 <= prime <= 100000.
    The solution must handle the largest allowed sizes in about a second.

Worked example:
    alternating_subtraction_count_mod_prime(20, 3) == 6
    The qualifying integers are n = 3, 6, 9, 11, 14, 17.
'''

ENTRY = "alternating_subtraction_count_mod_prime"

def brute(limit, prime):
    count = 0
    for n in range(1, limit):
        digits = [int(ch) for ch in str(n)]
        value = 0
        for i, digit in enumerate(digits):
            if i % 2 == 0:
                value += digit
            else:
                value -= digit
        if value % prime == 0:
            count += 1
    return count

def gen_small(rng):
    return [
        (0, 2),
        (1, 2),
        (2, 2),
        (3, 3),
        (10, 2),
        (10, 3),
        (10, 5),
        (10, 7),
        (11, 11),
        (20, 3),
        (20, 5),
        (20, 7),
        (25, 13),
        (30, 11),
        (50, 7),
        (50, 13),
        (100, 3),
        (100, 5),
        (100, 7),
        (100, 11),
        (100, 13),
        (101, 17),
        (1000, 3),
        (1000, 7),
        (1000, 13),
        (1000, 97),
        (1234, 5),
        (1234, 11),
        (1234, 13),
        (5000, 7),
        (5000, 97),
    ]

def gen_large(rng):
    return [
        (10 ** 18, 97),
        (10 ** 18 - 1, 99991),
        (10 ** 17, 997),
    ]
