import random

SPEC = '''
xor_basis_cutoff_batch(basis, queries)

You are given an expanding integer basis: a list of nonnegative Python integers, interpreted as bitsets over bits 0..d-1. The basis grows by prefixes: basis[:k] is the set of vectors available after k expansions. For a query integer q, define its rank cutoff as the smallest integer k in 1..len(basis) such that q is the XOR of some subset of basis[:k]. The empty subset has XOR 0. If no such k exists, the cutoff is -1.

Return a list of the same length as queries, one cutoff per query, in the same order.

Rules:
- XOR is bitwise XOR on Python integers.
- basis may contain zero vectors, duplicates, and dependent vectors.
- queries may contain zero.
- If len(basis) == 0, every query has cutoff -1.
- Input size limits: len(basis) and len(queries) are at most 160; every integer is below 2^160; bit length is at most 160.
- The solution must handle the largest sizes in about a second.

Worked example:
basis = [1, 2, 4]
queries = [3, 7, 8]
returns [2, 3, -1]
because 3 = 1 xor 2, 7 = 1 xor 2 xor 4, and 8 is not representable.
'''

ENTRY = "xor_basis_cutoff_batch"


def brute(basis, queries):
    n = len(basis)
    answer = []
    for q in queries:
        cutoff = -1
        for k in range(1, n + 1):
            found = False
            for mask in range(0, 1 << k):
                x = 0
                for i in range(k):
                    if (mask >> i) & 1:
                        x ^= basis[i]
                if x == q:
                    found = True
                    break
            if found:
                cutoff = k
                break
        answer.append(cutoff)
    return answer


def gen_small(rng):
    edge = [
        ([], []),
        ([], [0]),
        ([], [7]),
        ([0], [0]),
        ([0], [1]),
        ([1], [1]),
        ([1], [0]),
        ([1], [2]),
        ([1, 2], [3]),
        ([1, 2], [1]),
        ([1, 2], [2]),
        ([1, 2], [0]),
        ([1, 2], [3, 3, 1]),
        ([1, 2, 3], [0]),
        ([1, 2, 3], [1]),
        ([1, 2, 3], [3]),
        ([1, 2, 3], [4]),
        ([5, 6], [3]),
        ([5, 6], [5]),
        ([5, 6], [7]),
        ([8, 9], [1]),
        ([8, 9], [8]),
        ([8, 9], [9]),
        ([15, 0], [15]),
        ([15, 15], [0]),
        ([1, 2, 4, 8], [15]),
        ([1, 2, 4, 8], [7]),
        ([1, 2, 4, 8], [16]),
        ([3, 5, 6], [0]),
        ([3, 5, 6], [3]),
        ([3, 5, 6], [5]),
        ([3, 5, 6], [6]),
        ([3, 5, 6], [7]),
        ([1, 2, 4], [7, 7, 0, 7]),
        ([1, 2, 4], [15, 15, 15]),
        ([1, 2, 4], [0, 0, 0]),
        ([5, 6, 3], [0, 3, 5, 6, 7]),
        ([2, 3, 1], [0, 2, 3, 1]),
    ]
    out = list(edge)
    for _ in range(12):
        n = rng.randint(0, 5)
        d = 4
        basis = [rng.getrandbits(d) for _ in range(n)]
        m = rng.randint(0, 4)
        queries = [rng.getrandbits(d) for _ in range(m)]
        out.append((basis, queries))
    return out


def gen_large(rng):
    out = []
    for _ in range(3):
        n = 150
        d = 150
        m = 150
        basis = []
        for _ in range(n):
            v = rng.getrandbits(d)
            while v == 0:
                v = rng.getrandbits(d)
            basis.append(v)
        queries = []
        for _ in range(m):
            if rng.random() < 0.6:
                k = rng.randint(1, n)
                q = 0
                for i in range(k):
                    if rng.random() < 0.5:
                        q ^= basis[i]
                queries.append(q)
            else:
                queries.append(rng.getrandbits(d))
        out.append((basis, queries))
    return out
