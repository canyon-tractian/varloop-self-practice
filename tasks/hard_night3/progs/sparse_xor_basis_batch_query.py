import itertools

SPEC = '''
sparse_xor_basis_batch_query: Given a large xor basis and many offline queries asking whether a query vector lies in the span of a specified subset of basis elements.

Function signature:
    sparse_xor_basis_batch_query(basis, queries)

Input:
    - basis is a list of m nonnegative integers. Each integer is a vector over GF(2)^n, with bit i (0-based) representing coordinate i.
    - queries is a list of q query tuples (v, S), where v is a nonnegative integer vector over GF(2)^n and S is a list of distinct indices into basis.
    - n is between 1 and 64.
    - m is between 0 and 600.
    - q is between 0 and 200.
    - Each S is a subset of range(m); its size may be 0 through m.
    - Basis vectors may be zero vectors, duplicates, or linearly dependent.

Output:
    - A list of q boolean values, in the same order as queries. The i-th value is True iff v is in the xor-span of {basis[j] for j in S}, otherwise False.

Rules:
    - Indices are 0-based.
    - S contains distinct indices only.
    - All vectors use the same n-bit universe.
    - The solution must handle the largest allowed inputs in about a second.

Worked example:
    basis = [0b011, 0b101]
    queries = [(0b110, [0, 1]), (0b111, [0, 1]), (0b000, [])]
    returns [True, False, True]
    because 0b011 xor 0b101 = 0b110, 0b111 is not in span{0b011, 0b101}, and the empty subset spans only 0b000.
'''

ENTRY = "sparse_xor_basis_batch_query"

def brute(basis, queries):
    results = []
    for v, S in queries:
        found = False
        for r in range(0, len(S) + 1):
            for combo in itertools.combinations(S, r):
                acc = 0
                for i in combo:
                    acc ^= basis[i]
                if acc == v:
                    found = True
                    break
            if found:
                break
        results.append(found)
    return results

def gen_small(rng):
    tuples = [
        ([], []),
        ([], [(0, [])]),
        ([0], [(0, [0])]),
        ([5], [(5, [0])]),
        ([5], [(6, [0])]),
        ([5, 5], [(0, [0, 1])]),
        ([5, 3], [(6, [0, 1])]),
        ([5, 3], [(7, [0, 1])]),
        ([1, 2, 4], [(7, [0, 1, 2])]),
        ([1, 2, 4], [(3, [0, 1])]),
        ([1, 2, 4], [(3, [0, 2])]),
        ([1, 2, 4], [(3, [])]),
        ([1, 2, 4], [(0, [0, 1, 2])]),
        ([1, 2, 4], [(4, [2])]),
        ([1, 2, 4], [(4, [0, 1, 2])]),
        ([1, 2, 4], [(5, [0, 2])]),
        ([1, 2, 4], [(5, [1, 2])]),
        ([0, 0, 0], [(0, [0, 1, 2])]),
        ([0, 0, 0], [(1, [0, 1, 2])]),
        ([1, 2, 4, 8], [(15, [0, 1, 2, 3])]),
        ([1, 2, 4, 8], [(15, [0, 1, 2])]),
        ([1, 2, 4, 8], [(9, [0, 3])]),
        ([1, 2, 4, 8], [(9, [1, 2])]),
        ([1, 2, 4, 8], [(6, [1, 2])]),
        ([1, 2, 4, 8], [(6, [0, 3])]),
        ([3, 5], [(6, [0, 1])]),
    ]
    for _ in range(20):
        nbits = rng.randint(1, 3)
        m = rng.randint(0, 4)
        basis = [rng.getrandbits(nbits) for _ in range(m)]
        q = rng.randint(0, 4)
        queries = []
        for _ in range(q):
            v = rng.getrandbits(nbits)
            k = rng.randint(0, min(m, 3))
            S = list(rng.sample(range(m), k))
            queries.append((v, S))
        tuples.append((basis, queries))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        nbits = 64
        m = 600
        basis = [rng.getrandbits(nbits) for _ in range(m)]
        q = 200
        queries = []
        for _ in range(q):
            v = rng.getrandbits(nbits)
            k = rng.randint(150, 300)
            S = list(rng.sample(range(m), k))
            queries.append((v, S))
        tuples.append((basis, queries))
    return tuples
