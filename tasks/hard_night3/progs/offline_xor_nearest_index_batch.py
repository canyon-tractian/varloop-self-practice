import random

SPEC = '''
offline_xor_nearest_index_batch(A, queries)

A is a list of n nonnegative integers. queries is a list of q triples (l, r, x), where 0 <= l <= r < n and x is a nonnegative integer. For each query, consider indices i in [l, r] inclusive and compute A[i] ^ x. Return a list of length q containing, for each query in order, the smallest index i in [l, r] that minimizes A[i] ^ x. If several indices attain the minimum xor, choose the smaller index.

Rules:
- Return exactly a list of q integers.
- Indices are 0-based.
- The range is inclusive on both ends.
- Ties are broken by smaller index only.
- Inputs are valid: n >= 0, q >= 0, 0 <= A[i] < 2**20, 0 <= x < 2**20, and 0 <= l <= r < n.
- Limits: n <= 100000 and q <= 100000. A solution must handle the largest sizes in about a second.

Worked example:
A = [3, 5, 3, 7]
queries = [(0, 3, 3), (1, 3, 5)]
Returns [0, 1]
Reason: for (0, 3, 3), xors are [0, 6, 0, 4], minimum 0 at indices 0 and 2, so return 0. For (1, 3, 5), xors are [0, 6, 2], minimum 0 at index 1, so return 1.
'''

ENTRY = "offline_xor_nearest_index_batch"

def brute(A, queries):
    answers = []
    for l, r, x in queries:
        best_xor = None
        best_index = None
        for i in range(l, r + 1):
            v = A[i] ^ x
            if best_xor is None or v < best_xor:
                best_xor = v
                best_index = i
        answers.append(best_index)
    return answers

def gen_small(rng):
    cases = [
        ([], []),
        ([7], [(0, 0, 7)]),
        ([7], [(0, 0, 8)]),
        ([1, 2, 3], [(0, 2, 0)]),
        ([5, 5], [(0, 1, 0)]),
        ([3, 3, 7], [(0, 2, 3)]),
        ([0, 0], [(0, 1, 9)]),
        ([2 ** 20 - 1], [(0, 0, 2 ** 20 - 1)]),
        ([2 ** 20 - 1, 0], [(0, 1, 2 ** 20 - 1)]),
        ([4, 1, 4], [(0, 2, 1)]),
        ([9, 9, 9], [(0, 2, 9)]),
        ([2, 8, 4], [(0, 2, 6)]),
        ([1, 4, 2], [(0, 2, 3)]),
        ([10, 20, 30], [(0, 2, 5)]),
        ([1, 2, 3, 4], [(1, 3, 3)]),
    ]
    for _ in range(20):
        n = rng.randint(0, 6)
        A = [rng.randint(0, 15) for _ in range(n)]
        q = rng.randint(0, 4)
        queries = []
        for _ in range(q):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            x = rng.randint(0, 15)
            queries.append((l, r, x))
        cases.append((A, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 100000
        A = [rng.randrange(1 << 20) for _ in range(n)]
        q = 100000
        queries = []
        for _ in range(q):
            l = rng.randrange(n)
            r = rng.randrange(l, n)
            x = rng.randrange(1 << 20)
            queries.append((l, r, x))
        cases.append((A, queries))
    return cases
