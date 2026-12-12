SPEC = '''
xor_basis_batch_prefix_nearest

Signature:
    xor_basis_batch_prefix_nearest(n, prefix_vectors, queries, k)

Definitions:
    - n is the dimension of binary vectors.
    - prefix_vectors is a list of m vectors, each a list of n bits (0 or 1). Vector i is the i-th indexed prefix vector.
    - queries is a list of q vectors, each a list of n bits.
    - Distance between two vectors is Hamming distance: the number of positions where they differ.
    - For each query vector, consider the distances to all indexed prefix vectors. Return the k-th smallest distance, using 1-based indexing.
    - If there are fewer than k prefix vectors, return -1 for that query.
    - Ties do not affect the answer because only the distance value is returned.

Return value:
    A list of q integers. Element j is the k-th nearest distance for queries[j], or -1 if k > len(prefix_vectors).

Rules:
    - n is between 1 and 30 inclusive.
    - len(prefix_vectors) is between 0 and 5000 inclusive.
    - len(queries) is between 0 and 5000 inclusive.
    - k is between 1 and 10 inclusive.
    - All vectors have exactly n bits.
    - The solution must handle the largest allowed sizes in about a second.

Worked example:
    n = 2
    prefix_vectors = [[0, 0], [1, 1], [1, 0]]
    queries = [[0, 1], [1, 1]]
    k = 2
    Distances for query [0, 1] are [1, 1, 2]; the 2nd smallest is 1.
    Distances for query [1, 1] are [2, 0, 1]; the 2nd smallest is 1.
    Return [1, 1].
'''

ENTRY = "xor_basis_batch_prefix_nearest"

def brute(n, prefix_vectors, queries, k):
    pv = [int(''.join(map(str, v)), 2) for v in prefix_vectors]
    qv = [int(''.join(map(str, v)), 2) for v in queries]
    out = []
    for qvec in qv:
        ds = [(qvec ^ pvec).bit_count() for pvec in pv]
        ds.sort()
        out.append(ds[k - 1] if 1 <= k <= len(ds) else -1)
    return out

def gen_small(rng):
    cases = [
        (1, [], [ [0] ], 1),
        (1, [ [0] ], [], 1),
        (1, [ [0] ], [ [0] ], 1),
        (1, [ [0] ], [ [1] ], 1),
        (2, [ [0, 0], [1, 1] ], [ [0, 1] ], 2),
        (2, [ [0, 0], [1, 1] ], [ [0, 1] ], 3),
        (2, [ [0, 0], [0, 0], [1, 1] ], [ [0, 0] ], 2),
        (3, [ [0, 0, 0], [1, 1, 1], [1, 0, 0] ], [ [1, 1, 0] ], 2),
        (3, [ [0, 0, 0], [1, 1, 1], [1, 0, 0] ], [ [1, 1, 0] ], 4),
        (4, [ [0, 0, 0, 0], [1, 1, 1, 1] ], [ [1, 0, 1, 0] ], 1),
        (1, [ [0], [1] ], [ [0], [1] ], 2),
        (2, [ [0, 0], [1, 1], [0, 1] ], [ [1, 0] ], 2),
        (5, [ [0, 0, 0, 0, 0], [1, 1, 1, 1, 1] ], [ [1, 0, 1, 0, 1] ], 2),
        (2, [ [0, 1], [1, 0] ], [ [0, 0] ], 2),
        (3, [ [1, 1, 1], [1, 1, 0], [1, 0, 1] ], [ [0, 0, 0] ], 3),
        (2, [ [0, 0], [1, 1] ], [ [0, 1], [1, 0] ], 1),
        (1, [ [1] ], [ [0] ], 1),
        (3, [ [0, 0, 0], [0, 0, 1], [0, 1, 0], [1, 0, 0] ], [ [1, 1, 1] ], 4),
    ]
    for _ in range(18):
        n = rng.randint(1, 3)
        m = rng.randint(0, 4)
        q = rng.randint(0, 3)
        k = rng.randint(1, 3)
        pv = [[rng.randint(0, 1) for _ in range(n)] for _ in range(m)]
        qv = [[rng.randint(0, 1) for _ in range(n)] for _ in range(q)]
        cases.append((n, pv, qv, k))
    return cases

def gen_large(rng):
    n = 30
    m = 5000
    q = 5000
    cases = []
    for k in (5, 10, 3):
        pv = [[rng.randint(0, 1) for _ in range(n)] for _ in range(m)]
        qv = [[rng.randint(0, 1) for _ in range(n)] for _ in range(q)]
        cases.append((n, pv, qv, k))
    return cases
