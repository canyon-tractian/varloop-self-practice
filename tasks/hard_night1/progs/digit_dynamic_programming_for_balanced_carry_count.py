import itertools

SPEC = '''
digit_dynamic_programming_for_balanced_carry_count(n, target, primes)

Count the number of length-n decimal strings whose column carry sum equals target, modulo each prime in primes.

A decimal string of length n may contain leading zeros. Write its digits from least significant to most significant as a_0, a_1, ..., a_{n-1}; a_0 is the rightmost digit. Let c_0 = 0. For i = 0, ..., n-1, compute s_i = 2*a_i + c_i, then set c_{i+1} = 1 if s_i >= 10 else 0. The column carry sum is sum_{i=0}^{n-1} c_{i+1}; it includes the carry produced by the most significant column.

Return a list of integers of length len(primes), where the j-th element is the number of such strings modulo primes[j]. If primes is empty, return [].

Limits: 0 <= n <= 1000, 0 <= target <= n, len(primes) <= 6, and each prime is between 2 and 10^9 and distinct. The solution must handle the largest sizes in about a second.

Worked example: digit_dynamic_programming_for_balanced_carry_count(2, 1, [7]) returns [1], because exactly 50 length-2 decimal strings have column carry sum 1 and 50 mod 7 = 1.
'''

ENTRY = "digit_dynamic_programming_for_balanced_carry_count"

def brute(n, target, primes):
    count = 0
    for digits in itertools.product("0123456789", repeat=n):
        a = list(reversed(digits))
        c = 0
        total = 0
        for d in a:
            s = 2 * int(d) + c
            if s >= 10:
                c = 1
                total += 1
            else:
                c = 0
        if total == target:
            count += 1
    return [count % p for p in primes]

def gen_small(rng):
    return [
        (0, 0, []),
        (0, 0, [2]),
        (0, 0, [2, 3, 5]),
        (0, 0, [2, 3, 5, 7, 11]),
        (0, 0, [997]),
        (1, 0, [7]),
        (1, 1, [7]),
        (1, 0, [2, 3, 5, 7]),
        (1, 1, [2, 3, 5, 7]),
        (1, 0, [2, 3, 5, 7, 11]),
        (1, 1, [2, 3, 5, 7, 11]),
        (1, 0, [997]),
        (1, 1, [997]),
        (1, 0, [991, 983]),
        (1, 1, [991, 983]),
        (1, 0, [997, 991]),
        (1, 1, [997, 991]),
        (1, 0, [101, 103]),
        (1, 1, [101, 103]),
        (1, 0, [13, 17]),
        (1, 1, [13, 17]),
        (1, 0, [5, 7, 11]),
        (1, 1, [5, 7, 11]),
        (2, 0, [7]),
        (2, 1, [7]),
        (2, 2, [7]),
        (2, 0, [2, 3, 5]),
        (2, 1, [2, 3, 5]),
        (2, 2, [2, 3, 5]),
        (2, 0, [11, 13]),
        (2, 1, [11, 13]),
        (2, 2, [11, 13]),
        (2, 0, [2, 3, 5, 7, 11]),
        (2, 1, [2, 3, 5, 7, 11]),
        (2, 2, [2, 3, 5, 7, 11]),
        (2, 0, [997]),
        (2, 1, [997]),
        (2, 2, [997]),
        (2, 0, [991, 983]),
        (2, 1, [991, 983]),
        (2, 2, [991, 983]),
        (2, 0, [997, 991]),
        (2, 1, [997, 991]),
        (2, 2, [997, 991]),
        (2, 0, [101, 103]),
        (2, 1, [101, 103]),
        (2, 2, [101, 103]),
        (2, 0, [13, 17]),
        (2, 1, [13, 17]),
        (2, 2, [13, 17]),
        (2, 0, [5, 7, 11]),
        (2, 1, [5, 7, 11]),
        (2, 2, [5, 7, 11]),
        (2, 1, []),
        (3, 0, [7]),
        (3, 1, [7]),
        (3, 2, [7]),
        (3, 3, [7]),
        (3, 0, [2, 3, 5, 7]),
        (3, 1, [2, 3, 5, 7]),
        (3, 2, [2, 3, 5, 7]),
        (3, 3, [2, 3, 5, 7]),
        (3, 0, [2, 3, 5, 7, 11]),
        (3, 1, [2, 3, 5, 7, 11]),
        (3, 2, [2, 3, 5, 7, 11]),
        (3, 3, [2, 3, 5, 7, 11]),
        (3, 0, [997]),
        (3, 1, [997]),
        (3, 2, [997]),
        (3, 3, [997]),
        (3, 0, [991, 983]),
        (3, 1, [991, 983]),
        (3, 2, [991, 983]),
        (3, 3, [991, 983]),
        (3, 0, [997, 991]),
        (3, 1, [997, 991]),
        (3, 2, [997, 991]),
        (3, 3, [997, 991]),
        (3, 0, [101, 103]),
        (3, 1, [101, 103]),
        (3, 2, [101, 103]),
        (3, 3, [101, 103]),
        (3, 0, [13, 17]),
        (3, 1, [13, 17]),
        (3, 2, [13, 17]),
        (3, 3, [13, 17]),
        (3, 0, [5, 7, 11]),
        (3, 1, [5, 7, 11]),
        (3, 2, [5, 7, 11]),
        (3, 3, [5, 7, 11]),
        (3, 1, []),
        (3, 2, [11, 101]),
        (3, 3, [97, 991]),
    ]

def gen_large(rng):
    return [
        (1000, 500, [2, 3, 5, 7, 11]),
        (1000, 1000, [97, 991]),
        (1000, 0, [13, 17, 19]),
    ]
