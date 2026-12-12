import itertools
import random

SPEC = '''
minimum_xor_basis_covering_set(vectors: list[int], required: list[int], r: int) -> int

You are given a multiset of GF(2) vectors represented as nonnegative integers (bitmasks) and a list of required basis directions. Each required vector is a unit vector e_i = 1 << i, and r equals len(required). Duplicates in vectors are distinct items. Vectors may be zero.

Choose a minimum-cardinality subset of vectors whose GF(2) span contains every required unit vector. Return the minimum subset size. Return -1 if no subset can contain all required vectors.

Input size limits: at most 3000 vectors, at most 60 bit positions, and 0 <= r <= 60. A correct solution must handle the largest inputs in about one second.

Worked example:
vectors = [3, 1]
required = [1, 2]
r = 2
The span of {3, 1} is {0, 1, 2, 3}, which contains both required vectors 1 and 2. One vector cannot contain both independent required directions, so the answer is 2.
'''

ENTRY = "minimum_xor_basis_covering_set"

def brute(vectors, required, r):
    def reduce_basis(basis, x):
        while x:
            p = x.bit_length() - 1
            if p in basis:
                x ^= basis[p]
            else:
                return x
        return 0

    def basis_from(items):
        basis = {}
        for v in items:
            v = reduce_basis(basis, v)
            if v:
                p = v.bit_length() - 1
                basis[p] = v
        return basis

    def contains_all(items):
        basis = basis_from(items)
        return all(reduce_basis(basis, q) == 0 for q in required)

    if r < 0:
        return -1
    for k in range(r, len(vectors) + 1):
        for combo in itertools.combinations(range(len(vectors)), k):
            if contains_all([vectors[i] for i in combo]):
                return k
    return -1

def gen_small(rng):
    cases = [
        ([], [], 0),
        ([], [1], 1),
        ([0], [], 0),
        ([0], [1], 1),
        ([1], [1], 1),
        ([1, 1], [1], 1),
        ([3], [1], 1),
        ([3], [1, 2], 2),
        ([3, 1], [1, 2], 2),
        ([3, 2], [1, 2], 2),
        ([5, 6], [1, 2], 2),
        ([5, 6, 3], [1, 2], 2),
        ([7], [1, 2, 4], 3),
        ([7, 1, 2], [1, 2, 4], 3),
        ([0, 0, 0], [1], 1),
        ([1, 2, 3], [1, 2], 2),
        ([1, 2, 4], [1, 2, 4], 3),
        ([1, 2, 4, 7], [1, 2, 4], 3),
        ([1, 2, 4, 8], [1, 2, 4], 3),
        ([1, 2, 4, 5], [1, 2, 4], 3),
        ([1, 2, 4, 6], [1, 2, 4], 3),
        ([1, 2, 4, 7, 8], [1, 2, 4, 8], 4),
    ]
    for _ in range(20):
        n = rng.randint(1, 4)
        m = rng.randint(0, 5)
        r = rng.randint(0, n)
        required = [1 << i for i in rng.sample(range(n), r)]
        vectors = [rng.getrandbits(n) for _ in range(m)]
        cases.append((vectors, required, r))
    return cases

def gen_large(rng):
    n = 60
    required_all = [1 << i for i in range(n)]
    required_low = [1 << i for i in range(30)]
    required_even = [1 << i for i in range(0, n, 2)]
    vectors_1 = [rng.getrandbits(n) for _ in range(3000)]
    vectors_2 = [rng.getrandbits(30) for _ in range(3000)]
    vectors_3 = [rng.getrandbits(n) for _ in range(3000)]
    return [
        (vectors_1, required_all, 60),
        (vectors_2, required_low, 30),
        (vectors_3, required_even, 30),
    ]
