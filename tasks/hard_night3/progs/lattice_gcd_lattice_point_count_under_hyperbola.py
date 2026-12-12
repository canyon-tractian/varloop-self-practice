import math

SPEC = '''
lattice_gcd_lattice_point_count_under_hyperbola(n, t)

Count ordered pairs (x, y) of positive integers such that x * y <= n and gcd(x, y) >= t. Return the count as an integer.

Constraints: n is an integer with 1 <= n <= 100000000; t is an integer with 10 <= t <= 10000. If t * t > n, return 0. The solution must handle the largest allowed inputs in about one second.

Worked example: lattice_gcd_lattice_point_count_under_hyperbola(200, 10) == 7.
'''

ENTRY = "lattice_gcd_lattice_point_count_under_hyperbola"

def brute(n, t):
    total = 0
    for x in range(1, n + 1):
        y_max = n // x
        for y in range(1, y_max + 1):
            if math.gcd(x, y) >= t:
                total += 1
    return total

def gen_small(rng):
    tuples = [
        (100, 10), (99, 10), (121, 11), (200, 10), (1000, 10),
        (10000, 10), (5000, 20), (2500, 50), (144, 12), (169, 13),
        (400, 20), (900, 30), (1600, 40), (3600, 60), (4900, 70),
        (10000, 100), (100, 11), (121, 10), (144, 10), (169, 10),
        (200, 20), (400, 10), (1000, 20), (10000, 20), (10000, 50),
        (10000, 1000), (10000, 10000), (2500, 10), (5000, 10), (10000, 70),
    ]
    return list(tuples)

def gen_large(rng):
    return [
        (100000000, 10),
        (100000000, 100),
        (100000000, 10000),
    ]
