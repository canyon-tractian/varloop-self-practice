import math

SPEC = '''
lattice_gcd_triple_count_bounded(N, p, k)

Count integer triples (a, b, c) with 1 <= a, b, c <= N such that:
1. p divides gcd(a, b);
2. gcd(a, c) == gcd(b, c) modulo p, i.e. gcd(a, c) % p == gcd(b, c) % p;
3. gcd(a, b, c) % p == k.

Return the number of such triples as an integer.

Input limits: N is an integer from 0 to 1000000; p is a prime; k is an integer with 0 <= k < p.
The solution must handle the largest sizes in about one second.

Worked example:
lattice_gcd_triple_count_bounded(2, 2, 0) == 1
The only qualifying triple is (2, 2, 2).
'''

ENTRY = "lattice_gcd_triple_count_bounded"

def brute(N, p, k):
    if N < 1:
        return 0
    count = 0
    for a in range(1, N + 1):
        for b in range(1, N + 1):
            gab = math.gcd(a, b)
            if gab % p != 0:
                continue
            for c in range(1, N + 1):
                gac = math.gcd(a, c)
                gbc = math.gcd(b, c)
                gabc = math.gcd(a, b, c)
                if gac % p != gbc % p:
                    continue
                if gabc % p != k:
                    continue
                count += 1
    return count

def gen_small(rng):
    return [
        (1, 2, 0), (1, 2, 1),
        (2, 2, 0), (2, 2, 1),
        (3, 2, 0), (3, 2, 1),
        (4, 2, 0), (4, 2, 1),
        (5, 2, 0), (5, 2, 1),
        (6, 2, 0), (6, 2, 1),
        (2, 3, 0), (2, 3, 1), (2, 3, 2),
        (3, 3, 0), (3, 3, 1), (3, 3, 2),
        (4, 3, 0), (4, 3, 1), (4, 3, 2),
        (5, 3, 0), (5, 3, 1), (5, 3, 2),
        (2, 5, 0), (2, 5, 1), (2, 5, 4),
        (3, 5, 2), (4, 5, 3), (5, 5, 4),
    ]

def gen_large(rng):
    return [
        (1000000, 2, 0),
        (1000000, 2, 1),
        (999999, 2, 1),
    ]
