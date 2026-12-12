import random

SPEC = '''
low_rank_xor_nearest_batch_lookup(basis, queries)

The codebook is generated from a low-rank binary basis.

- `basis` is a list of `r` binary strings. Every string has the same length `n`. If `basis` is empty, then `n = 0`.
- `queries` is a list of binary strings, each of length `n`.
- The codebook consists of all vectors obtained by XOR-ing a subset of the basis vectors. The empty subset gives the zero vector.
- Codewords are indexed by masks from `0` to `2**r - 1`. Bit `i` of a mask, counting from the least significant bit, says whether `basis[i]` is included. If the basis vectors are linearly dependent, different masks may produce the same vector; masks are still distinct codeword indices.
- The XOR distance between two binary strings of length `n` is the number of positions in which they differ.
- For each query, find the codeword mask with minimum XOR distance from the query. If several masks tie, choose the smallest mask.
- Return a list of integers, one per query, in query order. If `queries` is empty, return `[]`.

Input size limits: `r <= 18`, `n <= 24`, and the number of queries is at most `400`. The solution must handle the largest sizes in about a second.

Worked example:
`basis = ['110', '011']`, `queries = ['000', '111', '100']`.
Codewords by mask: `0 -> '000'`, `1 -> '110'`, `2 -> '011'`, `3 -> '101'`.
Distances:
- query `'000'`: `[0, 2, 2, 2]`, best mask `0`.
- query `'111'`: `[3, 1, 1, 1]`, best mask `1` by tie-breaking.
- query `'100'`: `[1, 1, 3, 1]`, best mask `0`.
Return `[0, 1, 0]`.
'''

ENTRY = "low_rank_xor_nearest_batch_lookup"

def brute(basis, queries):
    r = len(basis)
    if r:
        n = len(basis[0])
    elif queries:
        n = len(queries[0])
    else:
        n = 0

    codewords = []
    for mask in range(1 << r):
        vec = [0] * n
        for i in range(r):
            if (mask >> i) & 1:
                b = basis[i]
                for j in range(n):
                    if b[j] == '1':
                        vec[j] ^= 1
        codewords.append(tuple(vec))

    answers = []
    for query in queries:
        qv = [1 if ch == '1' else 0 for ch in query]
        best_dist = None
        best_mask = None
        for mask, vec in enumerate(codewords):
            dist = 0
            for a, b in zip(qv, vec):
                if a != b:
                    dist += 1
            if best_dist is None or dist < best_dist:
                best_dist = dist
                best_mask = mask
        answers.append(best_mask)
    return answers

def gen_small(rng):
    cases = [
        ([], []),
        ([], ['']),
        (['0'], ['0']),
        (['1'], ['0']),
        (['1'], ['1']),
        (['11'], ['00']),
        (['11'], ['11']),
        (['11'], ['01']),
        (['10', '01'], ['11']),
        (['10', '01'], ['00']),
        (['10', '01'], ['10']),
        (['10', '11'], ['01']),
        (['10', '10'], ['00']),
        (['10', '10'], ['10']),
        (['101', '010', '111'], ['000']),
        (['101', '010', '111'], ['111']),
        (['101', '010', '111'], ['001']),
        (['1111', '0001', '1110'], ['0000']),
        (['1111', '0001', '1110'], ['1111']),
        (['1010', '0101', '1111'], ['0011']),
        (['1100', '0011', '1111'], ['1000']),
        (['1100', '0011', '1111'], ['0000']),
        (['1100', '0011', '1111'], ['1111']),
    ]
    for _ in range(10):
        r = rng.randint(0, 3)
        n = rng.randint(1, 4) if r else 0
        basis = [''.join(rng.choice('01') for _ in range(n)) for _ in range(r)]
        q = rng.randint(0, 4)
        queries = [''.join(rng.choice('01') for _ in range(n)) for _ in range(q)]
        cases.append((basis, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        r = 18
        n = 24
        q = 400
        basis = [''.join(rng.choice('01') for _ in range(n)) for _ in range(r)]
        queries = [''.join(rng.choice('01') for _ in range(n)) for _ in range(q)]
        cases.append((basis, queries))
    return cases
