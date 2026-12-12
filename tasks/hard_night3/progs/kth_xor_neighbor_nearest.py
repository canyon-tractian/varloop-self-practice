SPEC = '''
kth_xor_neighbor_nearest(x, n, k)

You are given an integer xor query point x, a hypercube dimension n, and a positive integer k.
The integer xor hypercube consists of all integers y with 0 <= y < 2^n.
The distance between two integers is the Hamming distance of their n-bit binary representations, i.e. popcount(x xor y).
The kth nearest integer to x is the y that would be kth in the ordering of all y in [0, 2^n - 1] by distance from x, with ties broken by increasing integer value.
The query point itself is at distance 0 and is the 1st nearest integer when k = 1.

Return the integer y.

Limits:
- 0 <= n <= 60
- 0 <= x < 2^n
- 1 <= k <= 2^n
- For n = 0, the only integer is 0 and k must be 1.
- The solution must handle n = 60 and k up to 2^60 in about a second.

Worked example:
kth_xor_neighbor_nearest(5, 4, 3) == 4
Reason: x = 5 = 0b0101. Distance 0 gives y = 5. Distance 1 gives y in {1, 4, 7, 13}; the second of these by integer value is 4, so the 3rd nearest integer is 4.
'''

ENTRY = "kth_xor_neighbor_nearest"

def brute(x, n, k):
    size = 1 << n
    items = []
    for y in range(size):
        d = (x ^ y).bit_count()
        items.append((d, y))
    items.sort(key=lambda item: (item[0], item[1]))
    return items[k - 1][1]

def gen_small(rng):
    cases = [
        (0, 0, 1),
        (0, 1, 1), (0, 1, 2), (1, 1, 1), (1, 1, 2),
        (0, 2, 1), (0, 2, 2), (0, 2, 3), (0, 2, 4),
        (1, 2, 1), (1, 2, 2), (1, 2, 3), (1, 2, 4),
        (2, 2, 1), (2, 2, 2), (2, 2, 3), (2, 2, 4),
        (3, 2, 1), (3, 2, 2), (3, 2, 3), (3, 2, 4),
        (0, 3, 1), (0, 3, 2), (0, 3, 4), (0, 3, 5), (0, 3, 8),
        (7, 3, 1), (7, 3, 8),
        (5, 4, 3), (5, 4, 16), (10, 4, 9), (15, 4, 1), (15, 4, 16),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 4)
        x = rng.getrandbits(n) if n else 0
        k = rng.randint(1, 1 << n)
        cases.append((x, n, k))
    return cases[:30]

def gen_large(rng):
    return [
        (rng.getrandbits(60), 60, rng.randint(1, 1 << 60))
        for _ in range(3)
    ]
