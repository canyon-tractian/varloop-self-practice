import itertools
import random

SPEC = '''
min_xor_vector_basis_covering(vectors, query)

vectors is a list of nonnegative Python integers, each interpreted as a bitmask over up to 64 bits. query is a nonnegative Python integer bitmask. All arithmetic is over GF(2): xor is bitwise XOR and "closure" means the GF(2) span of a set of vectors.

A basis of the given vectors is a subset B of indices whose corresponding vectors are linearly independent and whose span equals the span of all given vectors. The closure of B is span(B).

Find a minimum-size basis B such that query is in span(B). If no such basis exists, return None. Otherwise return a tuple (rank, indices), where rank = |B| and indices is the sorted tuple of chosen indices.

Lexicographic tie-breaking: among all minimum-size bases satisfying the requirement, choose the one whose sorted index tuple is lexicographically smallest.

Input size limits: len(vectors) <= 20000, all integers < 2^64, and a good solution must handle the largest cases in about one second.

Worked example:
vectors = [3, 5, 6]
query = 6
Output: (2, (0, 1))
Reason: v0 = 0b011, v1 = 0b101, v2 = 0b110 = v0 xor v1, so the rank is 2. The lexicographically smallest basis is indices (0, 1), and query 6 is in their span.
'''

ENTRY = "min_xor_vector_basis_covering"


def brute(vectors, query):
    def rank_vectors(vecs):
        basis = {}
        for v in vecs:
            x = v
            while x:
                p = x.bit_length() - 1
                if p in basis:
                    x ^= basis[p]
                else:
                    basis[p] = x
                    break
        return len(basis)

    def in_span(vecs, q):
        basis = {}
        for v in vecs:
            x = v
            while x:
                p = x.bit_length() - 1
                if p in basis:
                    x ^= basis[p]
                else:
                    basis[p] = x
                    break
        x = q
        while x:
            p = x.bit_length() - 1
            if p in basis:
                x ^= basis[p]
            else:
                return False
        return True

    n = len(vectors)
    rank_all = rank_vectors(vectors)
    for size in range(0, n + 1):
        for idxs in itertools.combinations(range(n), size):
            bvecs = [vectors[i] for i in idxs]
            if rank_vectors(bvecs) != rank_all:
                continue
            if not in_span(bvecs, query):
                continue
            return (size, idxs)
    return None


def gen_small(rng):
    cases = [
        ([], 0),
        ([], 1),
        ([0], 0),
        ([0], 1),
        ([5], 5),
        ([5], 0),
        ([5], 3),
        ([3, 5, 6], 6),
        ([3, 5, 6], 7),
        ([1, 2, 3], 3),
        ([1, 2, 3], 0),
        ([4, 4, 4], 4),
        ([4, 4, 4], 0),
        ([1, 1, 2], 2),
        ([1, 1, 2], 3),
        ([0, 0, 0], 0),
        ([0, 0, 0], 1),
        ([6, 3, 5], 6),
        ([6, 3, 5], 7),
        ([0b101, 0b011, 0b110], 0b111),
        ([0b101, 0b011, 0b110], 0b000),
        ([0b001, 0b010, 0b100], 0b111),
        ([0b001, 0b010, 0b100], 0b000),
        ([0b111, 0b111, 0b111], 0b111),
        ([0b111, 0b111, 0b111], 0b000),
    ]
    while len(cases) < 30:
        d = rng.randint(1, 4)
        n = rng.randint(0, 6)
        mask = (1 << d) - 1
        vecs = [rng.randint(0, mask) for _ in range(n)]
        q = rng.randint(0, mask)
        cases.append((vecs, q))
    return cases[:30]


def gen_large(rng):
    cases = []
    for _ in range(3):
        d = 64
        n = 20000
        vecs = [rng.getrandbits(d) for _ in range(n)]
        q = rng.getrandbits(d)
        cases.append((vecs, q))
    return cases
