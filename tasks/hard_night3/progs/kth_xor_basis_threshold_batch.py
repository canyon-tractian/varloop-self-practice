import random

SPEC = '''
kth_xor_basis_threshold_batch(queries, vectors, k)

You are given:
- queries: a list of integers, each a d-bit query point.
- vectors: a list of integers, each a d-bit basis-normalized xor vector.
- k: an integer between 0 and d inclusive.

Let d be the maximum bit length among queries and vectors, at least 1.
For an integer threshold t from 0 to max(vectors) inclusive (or only t = 0 when vectors is empty), consider the set
    { q xor v : v in vectors and v <= t }
for a query q. Its rank is the dimension over GF(2) of the span of those d-bit vectors.

Return a list of the same length as queries. For each query, return the smallest integer threshold t in the allowed range at which the rank equals k. If no such threshold exists, return -1 for that query.

Input limits: len(queries) <= 3000, len(vectors) <= 3000, d <= 12, vector values <= 3000, query values <= 4095, and 0 <= k <= d. A correct solution must handle the largest inputs in about a second.

Worked example:
queries = [1, 2]
vectors = [2, 3]
k = 1
d = 2, max(vectors) = 3.
For q = 1: rank is 0 at t = 0, 1; at t = 2 the vector 2 is included and 1 xor 2 = 3, rank 1, so answer 2.
For q = 2: rank is 0 at t = 0, 1, 2; at t = 3 vectors 2 and 3 are included and 2 xor 3 = 1, rank 1, so answer 3.
Return [2, 3].
'''

ENTRY = "kth_xor_basis_threshold_batch"

def brute(queries, vectors, k):
    def rank(vecs, d):
        basis = [0] * d
        for v in vecs:
            x = v
            while x:
                b = x.bit_length() - 1
                if basis[b]:
                    x ^= basis[b]
                else:
                    basis[b] = x
                    break
        return sum(1 for b in basis if b)

    if not queries:
        return []
    d = 1
    for x in list(queries) + list(vectors):
        d = max(d, x.bit_length())
    max_t = max(vectors) if vectors else 0
    answers = []
    for q in queries:
        found = -1
        for t in range(0, max_t + 1):
            vecs = [q ^ v for v in vectors if v <= t]
            if rank(vecs, d) == k:
                found = t
                break
        answers.append(found)
    return answers

def gen_small(rng):
    fixed = [
        ([], [], 0),
        ([], [1], 1),
        ([0], [], 0),
        ([0], [], 1),
        ([0], [0], 0),
        ([0], [0], 1),
        ([1], [2], 1),
        ([1], [2], 2),
        ([1, 2], [2, 3], 1),
        ([1, 2], [2, 3], 2),
        ([5], [1, 2, 4], 3),
        ([5], [1, 2, 4], 4),
        ([7], [7], 1),
        ([7], [7], 0),
        ([3], [5], 1),
        ([3], [5], 2),
        ([0, 1, 2, 3], [1, 2, 3], 2),
        ([0, 1, 2, 3], [1, 2, 3], 3),
        ([4], [4, 4, 4], 1),
        ([4], [4, 4, 4], 2),
        ([2], [1, 2, 3], 2),
        ([2], [1, 2, 3], 3),
        ([6], [3, 5, 6], 2),
        ([6], [3, 5, 6], 3),
        ([8], [8], 1),
    ]
    out = list(fixed)
    for _ in range(10):
        q = [rng.randint(0, 7) for _ in range(rng.randint(1, 4))]
        v = [rng.randint(0, 7) for _ in range(rng.randint(0, 4))]
        k = rng.randint(0, 3)
        out.append((q, v, k))
    return out

def gen_large(rng):
    return [
        ([rng.randint(0, 4095) for _ in range(3000)],
         [rng.randint(0, 3000) for _ in range(3000)],
         6),
        ([rng.randint(0, 4095) for _ in range(3000)],
         [rng.randint(0, 3000) for _ in range(3000)],
         0),
        ([rng.randint(0, 4095) for _ in range(3000)],
         [rng.randint(0, 3000) for _ in range(3000)],
         12),
    ]
