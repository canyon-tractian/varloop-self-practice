import itertools

SPEC = '''
digit_sum_eq_product_orbit_count(n, p, B)

Count length-n strings over the decimal digits 0-9 such that:
- every digit d in the string satisfies d <= B; a digit d > B is an overflowing digit and any string containing one is rejected;
- the ordinary integer sum S of the digits is congruent modulo p to the ordinary integer product P of the digits: S % p == P % p;
- for n = 0, the empty string has S = 0 and P = 1, so it is accepted only when 0 == 1 modulo p.

Return the exact integer count of accepted strings.

Input limits:
- n is an integer with 0 <= n <= 100000;
- p is a prime with p in {2, 3, 5};
- B is an integer with 0 <= B <= 9.

The solution must handle the largest sizes in about a second.

Worked example:
digit_sum_eq_product_orbit_count(2, 5, 1)
Allowed digits are {0, 1}. The strings are "00", "01", "10", "11".
Only "00" has sum 0 and product 0 modulo 5, so the return value is 1.
'''

ENTRY = "digit_sum_eq_product_orbit_count"


def brute(n, p, B):
    digits = list(range(0, B + 1))
    count = 0
    for tup in itertools.product(digits, repeat=n):
        s = sum(tup)
        prod = 1
        for d in tup:
            prod *= d
        if s % p == prod % p:
            count += 1
    return count


def gen_small(rng):
    return [
        (0, 2, 9),
        (0, 3, 0),
        (0, 5, 9),
        (1, 2, 9),
        (1, 3, 0),
        (1, 5, 4),
        (2, 2, 0),
        (2, 3, 1),
        (2, 5, 2),
        (2, 2, 9),
        (3, 2, 1),
        (3, 3, 2),
        (3, 5, 3),
        (3, 2, 9),
        (4, 2, 1),
        (4, 3, 1),
        (4, 5, 2),
        (4, 2, 2),
        (2, 5, 9),
        (3, 5, 9),
        (2, 3, 9),
        (3, 2, 9),
        (4, 5, 1),
        (4, 3, 0),
        (5, 2, 0),
        (5, 3, 1),
        (6, 2, 1),
        (7, 2, 1),
        (2, 2, 5),
        (3, 5, 4),
        (4, 2, 3),
    ]


def gen_large(rng):
    return [
        (100000, 5, 9),
        (100000, 3, 2),
        (100000, 2, 9),
    ]
