SPEC = '''
xor_basis_rank_query_batch(vectors, queries)

vectors is a list of nonnegative integers, each a bitmask over bits 0..59.
queries is a list of valid indices into vectors.

Compute the reduced xor basis of vectors: the pivot of a vector is its highest set bit;
each basis vector has that pivot and zeros in all other pivot bits.

The xor rank of a vector v is the minimum number of basis vectors whose xor equals v.
If v is not in the span of vectors, return -1.

Return a list of integers, one for each query, in the same order.

Limits: 0 <= len(vectors) <= 2000, 0 <= len(queries) <= 2000,
each vector is < 2^60, and every query index is valid.
All three largest test cases must finish in about one second.

Worked example:
vectors = [6, 5, 3]
queries = [0, 1, 2]
return [2, 1, 1]

Here the basis is {5, 3}; 6 = 5 xor 3, 5 = 5, and 3 = 3.
'''

ENTRY = "xor_basis_rank_query_batch"

def brute(vectors, queries):
    basis = []
    for v in vectors:
        x = v
        while x:
            p = x.bit_length() - 1
            b = None
            for cand in basis:
                if cand.bit_length() - 1 == p:
                    b = cand
                    break
            if b is None:
                basis.append(x)
                break
            x ^= b

    out = []
    for q in queries:
        v = vectors[q]
        if v == 0:
            out.append(0)
            continue
        best = None
        size = len(basis)
        for mask in range(1, 1 << size):
            x = 0
            for i in range(size):
                if (mask >> i) & 1:
                    x ^= basis[i]
            if x == v:
                c = bin(mask).count('1')
                if best is None or c < best:
                    best = c
        out.append(best if best is not None else -1)
    return out

def gen_small(rng):
    cases = [
        ([], []),
        ([0], [0]),
        ([5], [0]),
        ([6, 5, 3], [0, 1, 2]),
        ([5, 5], [0, 1]),
        ([6, 5], [0, 1]),
        ([0b1010, 0b0101, 0b1111], [0, 1, 2]),
        ([0b1111, 0b0001, 0b1110], [0, 1, 2]),
        ([0b0011, 0b1100, 0b1111], [0, 1, 2]),
        ([0b1000, 0b0111, 0b1111], [0, 1, 2]),
        ([0b1010, 0b0110, 0b1100], [0, 1, 2]),
        ([0b1100, 0b0110, 0b0011], [0, 1, 2]),
    ]
    while len(cases) < 30:
        m = rng.randint(1, 4)
        n = rng.randint(1, 5)
        vectors = [rng.getrandbits(m) for _ in range(n)]
        qn = rng.randint(1, min(3, n))
        queries = [rng.randrange(n) for _ in range(qn)]
        cases.append((vectors, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 2000
        vectors = [rng.getrandbits(60) for _ in range(n)]
        queries = [rng.randrange(n) for _ in range(2000)]
        cases.append((vectors, queries))
    return cases
