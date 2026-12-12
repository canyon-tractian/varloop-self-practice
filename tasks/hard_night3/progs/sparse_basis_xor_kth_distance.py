import math
import itertools

SPEC = '''
sparse_basis_xor_kth_distance(n, basis, query, k, m)

You are given n (0 <= n <= 12), a GF(2) xor basis `basis` (a list of r integers, 0 <= r <= 2000, each an n-bit bitmask), a query `query` (an n-bit bitmask), an integer k (1 <= k <= the number of combinations), and an integer m (0 <= m <= 3).

Consider every subset S of basis indices with |S| <= m. Let y(S) = query xor (xor of basis[i] for i in S). The xor distance is the number of set bits of y(S). Return the kth smallest xor distance among all such combinations, counting combinations with multiplicity, 1-indexed. The empty subset is allowed. Ties are returned as repeated distances.

Input limits: n <= 12, r <= 2000, m <= 3, and k is valid. A solution must handle the largest inputs in about one second.

Worked example: n=3, basis=[0b001, 0b010], query=0b000, k=2, m=1. The combinations have distances 0 (empty), 1 (basis[0]), and 1 (basis[1]). The sorted distances are [0, 1, 1], so k=2 returns 1.
'''

ENTRY = "sparse_basis_xor_kth_distance"

def brute(n, basis, query, k, m):
    r = len(basis)
    distances = []
    for size in range(0, min(m, r) + 1):
        for indices in itertools.combinations(range(r), size):
            y = query
            for i in indices:
                y ^= basis[i]
            distances.append(bin(y).count('1'))
    distances.sort()
    return distances[k - 1]

def gen_small(rng):
    return [
        (0, [], 0, 1, 0),
        (1, [], 1, 1, 0),
        (1, [], 1, 1, 2),
        (2, [1], 1, 1, 1),
        (2, [1], 1, 2, 1),
        (2, [1], 2, 1, 1),
        (2, [1], 2, 2, 1),
        (2, [1, 2], 0, 1, 1),
        (2, [1, 2], 0, 2, 1),
        (2, [1, 2], 0, 3, 1),
        (2, [1, 2], 0, 4, 2),
        (3, [1, 2, 4], 7, 1, 1),
        (3, [1, 2, 4], 7, 4, 1),
        (3, [1, 2, 4], 7, 1, 2),
        (3, [1, 2, 4], 7, 4, 2),
        (3, [1, 2, 4], 7, 7, 2),
        (3, [1, 2, 4], 7, 8, 3),
        (4, [1, 2, 4, 8], 15, 1, 2),
        (4, [1, 2, 4, 8], 15, 6, 2),
        (4, [1, 2, 4, 8], 15, 7, 2),
        (4, [1, 2, 4, 8], 15, 11, 2),
        (3, [1, 1], 0, 3, 1),
        (3, [0, 1], 0, 3, 1),
        (3, [0], 0, 2, 1),
        (3, [1, 2], 3, 1, 0),
        (2, [1, 2], 0, 4, 2),
        (1, [1], 1, 2, 1),
        (1, [1], 0, 2, 1),
        (4, [1, 2, 4, 8], 0, 11, 2),
        (2, [3], 1, 2, 1),
        (3, [5, 6], 3, 3, 1),
    ]

def gen_large(rng):
    n = 12
    r = 2000
    m = 3
    total = sum(math.comb(r, i) for i in range(0, m + 1))
    result = []
    for k in (1, total // 2, total):
        basis = []
        for _ in range(r):
            weight = rng.choice([1, 2])
            value = 0
            for bit in rng.sample(range(n), weight):
                value |= 1 << bit
            basis.append(value)
        query_weight = rng.choice([1, 2])
        query = 0
        for bit in rng.sample(range(n), query_weight):
            query |= 1 << bit
        result.append((n, basis, query, k, m))
    return result
