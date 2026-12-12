import random

SPEC = '''
affine_xor_nearest_neighbor_batch(basis, offset, queries)

Given an affine subspace over GF(2):
    A = { offset XOR XOR_{i in T} basis[i] : T subset {0, ..., len(basis)-1} }.

For each query q in queries, return the minimum Hamming distance between q and any vector in A,
where Hamming distance is the number of bit positions where the two vectors differ.

Return a list of integers, one per query, in the same order as queries.

Rules:
- All vectors are lists of 0/1 integers of length n.
- basis may be empty, may contain zero vectors or duplicates.
- offset is arbitrary.
- queries may be empty.
- n <= 24, len(basis) <= 22, len(queries) <= 40.
- The solution must handle the largest allowed sizes in about a second.
- Brute force over all 2^len(basis) subset XORs is far too slow at the largest sizes.

Worked example:
basis = [[1, 1, 0], [0, 1, 1]]
offset = [1, 0, 0]
queries = [[1, 1, 1], [0, 0, 0]]

A = {[1, 0, 0], [0, 1, 0], [1, 1, 1], [0, 0, 1]}.
The query [1, 1, 1] is in A, so distance 0.
The query [0, 0, 0] has distance 1 to [1, 0, 0], [0, 1, 0], and [0, 0, 1], so distance 1.
Return [0, 1].
'''

ENTRY = "affine_xor_nearest_neighbor_batch"


def brute(basis, offset, queries):
    n = len(offset)
    m = len(basis)
    vectors = []
    for mask in range(1 << m):
        x = list(offset)
        for i in range(m):
            if (mask >> i) & 1:
                b = basis[i]
                for j in range(n):
                    if b[j]:
                        x[j] ^= 1
        vectors.append(x)

    ans = []
    for q in queries:
        best = n + 1
        for x in vectors:
            d = 0
            for j in range(n):
                if q[j] != x[j]:
                    d += 1
            if d < best:
                best = d
        ans.append(best)
    return ans


def gen_small(rng):
    cases = [
        ([], [0, 1], []),
        ([], [1, 0, 1], [[1, 0, 1], [0, 0, 0]]),
        ([[1]], [0], [[0], [1]]),
        ([[1, 0], [0, 1]], [1, 1], [[1, 0], [0, 1], [1, 1], [0, 0]]),
        ([[1, 1]], [0, 0], [[1, 0]]),
        ([[1]], [0], [[1]]),
        ([[1, 0], [1, 0]], [0, 0], [[1, 0]]),
        ([[0, 0], [1, 0]], [1, 1], [[1, 1], [0, 0]]),
        ([[1, 1, 1]], [0, 0, 0], [[1, 1, 1], [0, 0, 0], [1, 0, 0]]),
        ([[1, 0, 1], [0, 1, 1]], [1, 1, 0], [[1, 1, 0], [0, 0, 0], [1, 0, 1]]),
        ([[0, 1, 1]], [1, 0, 1], [[1, 0, 1], [0, 1, 0]]),
        ([[1, 1], [1, 0], [0, 1]], [0, 0], [[1, 1], [0, 1], [1, 0]]),
    ]

    for _ in range(22):
        n = rng.randint(1, 3)
        m = rng.randint(0, 3)
        basis = [[rng.randint(0, 1) for _ in range(n)] for _ in range(m)]
        offset = [rng.randint(0, 1) for _ in range(n)]
        queries = [[rng.randint(0, 1) for _ in range(n)] for _ in range(rng.randint(0, 3))]
        cases.append((basis, offset, queries))

    return cases


def gen_large(rng):
    n = 24
    m = 22
    qcount = 40
    basis = [[1 if i == j else 0 for j in range(n)] for i in range(m)]

    cases = []
    for _ in range(3):
        offset = [rng.randint(0, 1) for _ in range(n)]
        queries = []
        for _ in range(qcount):
            x = [rng.randint(0, 1) for _ in range(m)] + list(offset[m:])
            q = list(x)
            q[m] ^= 1  # flip bit 22, outside the span of basis
            queries.append(q)
        cases.append((basis, offset, queries))
    return cases
