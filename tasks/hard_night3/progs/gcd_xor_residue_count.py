import math

SPEC = '''
gcd_xor_residue_count

Signature:
    gcd_xor_residue_count(l, r, m, a, b)

Return value:
    A Python int: the number of pairs i < j with i, j in [l, r] such that
    gcd(i, j) mod m == b and (i XOR j) mod m == a.

Rules:
    - m is always 2.
    - a and b are integers with 0 <= a, b < m.
    - xor means bitwise XOR.
    - gcd means the positive greatest common divisor.
    - If l > r, return 0. If l == r, return 0.
    - Count each unordered pair once, using i < j.

Input size limits:
    - 1 <= l <= r <= 10^9
    - m = 2
    - a, b in {0, 1}
    - The solution must handle the largest sizes in about one second.

Worked example:
    gcd_xor_residue_count(1, 4, 2, 0, 0) == 1
    The only qualifying pair is (2, 4): gcd(2, 4) = 2, so gcd(2, 4) mod 2 = 0,
    and 2 XOR 4 = 6, so 6 mod 2 = 0.
'''

ENTRY = "gcd_xor_residue_count"

def brute(l, r, m, a, b):
    if l > r:
        return 0
    count = 0
    for i in range(l, r + 1):
        for j in range(i + 1, r + 1):
            if math.gcd(i, j) % m == b and (i ^ j) % m == a:
                count += 1
    return count

def gen_small(rng):
    tuples = [
        (1, 1, 2, 0, 0),
        (1, 1, 2, 1, 1),
        (5, 5, 2, 0, 1),
        (1, 2, 2, 0, 0),
        (1, 2, 2, 1, 1),
        (1, 2, 2, 0, 1),
        (1, 2, 2, 1, 0),
        (1, 3, 2, 0, 0),
        (1, 3, 2, 1, 1),
        (1, 3, 2, 0, 1),
        (1, 3, 2, 1, 0),
        (1, 4, 2, 0, 0),
        (1, 4, 2, 1, 1),
        (1, 4, 2, 0, 1),
        (1, 4, 2, 1, 0),
        (2, 4, 2, 0, 0),
        (2, 4, 2, 1, 1),
        (2, 4, 2, 0, 1),
        (2, 4, 2, 1, 0),
        (3, 4, 2, 0, 0),
        (3, 4, 2, 1, 1),
        (3, 4, 2, 0, 1),
        (3, 4, 2, 1, 0),
        (1, 5, 2, 0, 0),
        (1, 5, 2, 1, 1),
        (1, 5, 2, 0, 1),
        (1, 5, 2, 1, 0),
    ]
    while len(tuples) < 25:
        l = rng.randint(1, 12)
        r = l + rng.randint(0, 12)
        a = rng.randint(0, 1)
        b = rng.randint(0, 1)
        tuples.append((l, r, 2, a, b))
    return tuples

def gen_large(rng):
    return [
        (1, 10 ** 9, 2, 0, 0),
        (1, 10 ** 9, 2, 1, 1),
        (7, 10 ** 9, 2, 0, 1),
    ]
