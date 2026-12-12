import random

SPEC = '''
xor_span_rank_after_batch_insertions(vectors, batch_sizes)

vectors is a list of m integer vectors. Each vector has length d and contains only 0s and 1s.
batch_sizes is a list of b positive integers whose sum equals m.
Process the vectors in order, in batches of sizes batch_sizes. After each batch, compute the GF(2) rank of the span of all vectors inserted so far.
Return a list of length b containing those ranks, in batch order.

GF(2) rank means the dimension of the span of the inserted vectors over the binary field GF(2), where addition is bitwise XOR and scalar multiplication is by 1.

Input size limits:
- 1 <= d <= 128
- 0 <= m <= 5000
- 0 <= b <= 50
- every batch_sizes entry is a positive integer and sum(batch_sizes) == m
- The solution must handle the largest sizes in about one second.

Worked example:
vectors = [[1, 0], [1, 1], [0, 1]]
batch_sizes = [1, 1, 1]
After batch 1 the span has rank 1. After batch 2 the span is still 2-dimensional. After batch 3 the span remains 2-dimensional.
Return [1, 2, 2].
'''

ENTRY = "xor_span_rank_after_batch_insertions"

def brute(vectors, batch_sizes):
    def rank(vecs):
        if not vecs:
            return 0
        d = len(vecs[0])
        basis = [0] * d
        total = 0
        for v in vecs:
            x = 0
            for j, bit in enumerate(v):
                if bit:
                    x |= (1 << j)
            y = x
            while y:
                p = y.bit_length() - 1
                if basis[p]:
                    y ^= basis[p]
                else:
                    basis[p] = y
                    total += 1
                    break
        return total

    inserted = []
    result = []
    idx = 0
    for batch_size in batch_sizes:
        for _ in range(batch_size):
            inserted.append(vectors[idx])
            idx += 1
        result.append(rank(inserted))
    return result

def gen_small(rng):
    cases = [
        ([], []),
        ([[1]], [1]),
        ([[0, 0], [0, 0]], [1, 1]),
        ([[1, 0], [1, 0]], [1, 1]),
        ([[1, 1], [1, 0], [0, 1]], [1, 1, 1]),
        ([[1, 0, 0], [0, 1, 0], [0, 0, 1]], [1, 1, 1]),
        ([[1, 1, 1], [1, 0, 0], [0, 1, 0], [0, 0, 1]], [2, 1, 1]),
        ([[1, 1], [1, 1], [1, 1]], [1, 1, 1]),
        ([[1], [1], [1]], [2, 1]),
        ([[0], [1], [0]], [1, 1, 1]),
    ]
    while len(cases) < 25:
        d = rng.randint(1, 4)
        m = rng.randint(1, 6)
        b = rng.randint(1, m)
        if b == 1:
            batch_sizes = [m]
        else:
            cuts = sorted(rng.sample(range(1, m), b - 1))
            batch_sizes = []
            prev = 0
            for cut in cuts:
                batch_sizes.append(cut - prev)
                prev = cut
            batch_sizes.append(m - prev)
        vectors = [[rng.randint(0, 1) for _ in range(d)] for _ in range(m)]
        cases.append((vectors, batch_sizes))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        d = 128
        m = 5000
        b = 50
        batch_size = m // b
        vectors = [[rng.randint(0, 1) for _ in range(d)] for _ in range(m)]
        cases.append((vectors, [batch_size] * b))
    return cases
