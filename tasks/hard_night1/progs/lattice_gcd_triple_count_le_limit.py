import math

SPEC = '''
Task: lattice_gcd_triple_count_le_limit(S, L)

S is a decimal string of length 1 to 18, with no leading zero and at least one nonzero digit.
Let T = int(S). L is an integer with 0 <= L <= 10**9.

digit_gcd(S) is the gcd of the decimal digits of S.
For nonnegative integers x, y, z, gcd(x, y, z) = gcd(gcd(x, y), z). Since T >= 1, this gcd is at least 1.

Count ordered triples (x, y, z) of nonnegative integers such that:
  x + y + z = T
  gcd(x, y, z) <= L
  gcd(x, y, z) divides digit_gcd(S)

Return the count as a Python integer.

Input size limits: S has length up to 18 and T up to 999999999999999999; L up to 10**9.
The solution must handle the largest sizes in about a second.

Worked example:
  lattice_gcd_triple_count_le_limit("12", 2) == 54
  digit_gcd("12") = gcd(1, 2) = 1, so only triples with gcd(x, y, z) = 1 qualify.
'''

ENTRY = "lattice_gcd_triple_count_le_limit"

def brute(S, L):
    T = int(S)
    gd = 0
    for ch in S:
        d = ord(ch) - 48
        gd = math.gcd(gd, d)
    count = 0
    for x in range(T + 1):
        for y in range(T - x + 1):
            z = T - x - y
            g = math.gcd(math.gcd(x, y), z)
            if g <= L and gd % g == 0:
                count += 1
    return count

def gen_small(rng):
    cases = [
        ("1", 0), ("1", 1), ("1", 5),
        ("2", 0), ("2", 1), ("2", 2), ("2", 10),
        ("3", 1), ("3", 3),
        ("5", 2), ("5", 5),
        ("10", 1), ("10", 2), ("10", 5),
        ("11", 1), ("11", 11),
        ("12", 1), ("12", 2), ("12", 3),
        ("20", 1), ("20", 2), ("20", 10),
        ("22", 1), ("22", 2), ("22", 3),
        ("30", 1), ("30", 3), ("30", 5),
        ("100", 1), ("100", 2), ("100", 10),
        ("123", 1), ("123", 3), ("123", 6),
    ]
    for _ in range(12):
        T = rng.randint(1, 12)
        cases.append((str(T), rng.randint(0, 4)))
    return cases

def gen_large(rng):
    return [
        ("999999999999999999", 10 ** 9),
        ("123456789012345678", 7),
        ("222222222222222222", 10 ** 9),
    ]
