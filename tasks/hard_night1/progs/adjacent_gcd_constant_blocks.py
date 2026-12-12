import math

SPEC = '''
adjacent_gcd_constant_blocks(a, m)

Given a list a of n positive integers and a positive integer m, partition a into the minimum number of contiguous blocks. A block of length 1 is always valid. A block of length k >= 2 is valid if and only if, for every adjacent pair inside the block, the gcd of those two integers has the same residue modulo m. Return the minimum possible number of blocks. For empty a, return 0.

Input limits: 0 <= n <= 200000; 1 <= a[i] <= 1000000000; 1 <= m <= 1000000000. The solution must handle the largest inputs in about one second.

Worked example: adjacent_gcd_constant_blocks([6, 10, 15, 21], 2) returns 2. The adjacent gcds are gcd(6, 10) = 2, gcd(10, 15) = 5, and gcd(15, 21) = 3. Modulo 2 they are 0, 1, 1, so the blocks [6, 10] and [15, 21] are valid, and two blocks are necessary.
'''

ENTRY = "adjacent_gcd_constant_blocks"


def brute(a, m):
    n = len(a)
    if n == 0:
        return 0

    def block_valid(l, r):
        if r == l:
            return True
        first = math.gcd(a[l], a[l + 1]) % m
        for t in range(l + 1, r):
            if math.gcd(a[t], a[t + 1]) % m != first:
                return False
        return True

    best = [n]

    def rec(i, count):
        if i == n:
            if count < best[0]:
                best[0] = count
            return
        for j in range(i, n):
            if block_valid(i, j):
                rec(j + 1, count + 1)

    rec(0, 0)
    return best[0]


def gen_small(rng):
    cases = [
        ([], 1),
        ([], 5),
        ([7], 1),
        ([7], 3),
        ([1, 2], 1),
        ([1, 2], 2),
        ([2, 4, 8], 2),
        ([6, 10, 15], 2),
        ([6, 10, 15, 21], 2),
        ([6, 10, 15, 21], 3),
        ([2, 3, 5, 7], 2),
        ([4, 6, 9, 15], 3),
        ([12, 18, 20], 2),
        ([12, 18, 20], 3),
        ([9, 15, 25], 5),
        ([9, 15, 25], 2),
        ([8, 12, 18], 4),
        ([8, 12, 18], 2),
        ([10, 15, 21], 5),
        ([10, 15, 21], 2),
        ([14, 21, 35], 7),
        ([14, 21, 35], 3),
        ([2, 4, 6, 8], 2),
        ([2, 4, 6, 8], 3),
        ([3, 6, 9, 12], 3),
        ([3, 6, 9, 12], 2),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 6)
        a = [rng.randint(1, 12) for _ in range(n)]
        m = rng.randint(1, 4)
        cases.append((a, m))
    return cases


def gen_large(rng):
    n = 200000
    even_a = [rng.randint(1, 500000000) * 2 for _ in range(n)]
    random_a = [rng.randint(1, 1000000000) for _ in range(n)]
    random_m = rng.randint(2, 1000000000)
    return [
        (even_a, 2),
        (random_a, 1),
        ([rng.randint(1, 1000000000) for _ in range(n)], random_m),
    ]
