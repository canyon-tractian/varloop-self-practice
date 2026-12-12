SPEC = '''
sparse_boundary_xor_enumeration(n, boundaries, r)

You are given n bit positions 0..n-1 and a list of sparse bitset boundaries. Each boundary is a sorted list of distinct positions. A vertex is a subset T of positions. Its xor-weight (Hamming weight) is the number of positions in T; its rank is that xor-weight. A vertex is a boundary vertex when it is not contained in any given boundary, meaning for every boundary B, T is not a subset of B. Enumerate boundary vertices in increasing xor-weight order and return how many have rank at least r.

Rules:
- Return an integer count.
- 0 <= n <= 28.
- 0 <= len(boundaries) <= 6.
- Each boundary contains at most 4 distinct positions from 0..n-1.
- r is an integer from -1 to n+1.
- If r <= 0, count all boundary vertices. If r > n, return 0.
- The largest cases have n = 28, six boundaries of size 4, and r in {14, 20, 28}; a correct solution must handle all three in about a second.

Worked example:
sparse_boundary_xor_enumeration(3, [[0, 1]], 2) == 3
'''

ENTRY = "sparse_boundary_xor_enumeration"

def brute(n, boundaries, r):
    bs = [set(b) for b in boundaries]
    count = 0
    for mask in range(1 << n):
        T = {i for i in range(n) if (mask >> i) & 1}
        if all(not T.issubset(B) for B in bs):
            if bin(mask).count("1") >= r:
                count += 1
    return count

def gen_small(rng):
    cases = [
        (0, [], 0),
        (0, [], 1),
        (1, [], 0),
        (1, [], 1),
        (1, [], 2),
        (2, [[]], 0),
        (2, [[]], 1),
        (2, [[0]], 0),
        (2, [[0]], 1),
        (2, [[0]], 2),
        (2, [[0, 1]], 1),
        (2, [[0, 1]], 2),
        (3, [[0, 1]], 2),
        (3, [[0, 1]], 3),
        (3, [[0, 1], [1, 2]], 2),
        (3, [[0, 1], [1, 2]], 3),
        (4, [[0, 1], [2, 3]], 2),
        (4, [[0, 1], [2, 3]], 3),
        (4, [[0, 1, 2]], 2),
        (4, [[0, 1, 2]], 3),
        (4, [[0, 1, 2]], 4),
        (5, [[0, 1], [2, 3], [4]], 2),
        (5, [[0, 1], [2, 3], [4]], 5),
        (5, [[0, 1, 2, 3]], 4),
        (5, [[0, 1, 2, 3]], 5),
        (5, [[0, 1, 2, 3]], 6),
        (5, [[0, 1, 2, 3]], -1),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 4)
        m = rng.randint(0, 2)
        bs = []
        for _ in range(m):
            size = rng.randint(0, min(3, n))
            bs.append(sorted(rng.sample(range(n), size)))
        r = rng.randint(-1, n + 1)
        cases.append((n, bs, r))
    return cases[:30]

def gen_large(rng):
    cases = []
    for r in (14, 20, 28):
        n = 28
        bs = []
        for _ in range(6):
            bs.append(sorted(rng.sample(range(n), 4)))
        cases.append((n, bs, r))
    return cases
