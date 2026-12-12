import math

SPEC = '''
Compute 1 plus the sum of Euler totient function values up to n.

Signature:
    summatory_totient_upto(n) -> int

Definition:
    For an integer n >= 0, let phi(i) be Euler's totient function for i >= 1, with phi(1) = 1.
    Return 1 + sum_{i=1}^{n} phi(i).
    For n = 0, the empty sum is 0, so return 1.

Rules:
    - n is a plain Python integer.
    - Return a plain Python int.
    - Do not print, read input, or modify any argument.
    - The solution must handle 0 <= n <= 10,000,000 in about a second.
    - Small inputs may be checked by direct enumeration; large inputs must not require O(n^2) work.

Worked example:
    summatory_totient_upto(5)
    phi(1), phi(2), phi(3), phi(4), phi(5) = 1, 1, 2, 2, 4
    sum = 10
    return 11
'''

ENTRY = "summatory_totient_upto"

def brute(n):
    total = 0
    for m in range(1, n + 1):
        phi = 0
        for k in range(1, m + 1):
            if math.gcd(k, m) == 1:
                phi += 1
        total += phi
    return total + 1

def gen_small(rng):
    values = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10,
              11, 12, 13, 14, 15, 16, 17, 18, 19, 20,
              24, 30, 100, 200]
    while len(values) < 30:
        values.append(rng.randint(0, 60))
    return [(n,) for n in values]

def gen_large(rng):
    return [(10 ** 7,), (9999991,), (9999999,)]
