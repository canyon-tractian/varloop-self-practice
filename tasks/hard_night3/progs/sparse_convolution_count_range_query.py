SPEC = '''
sparse_convolution_count_range_query(a, b, queries)

a and b are dictionaries mapping integer indices to integer coefficients.
queries is a list of [lo, hi] intervals with lo <= hi.

For every ordered pair (i, j) with i in a and j in b, add a[i] * b[j] to the convolution value at index i + j.
For each query [lo, hi], return the sum of all convolution values at indices x satisfying lo <= x <= hi.
Return a list of integers, one per query, in the same order as queries.

Rules:
- Keys of a and b are unique integers.
- Coefficients may be zero; zero-coefficient entries contribute zero.
- Indices may be negative.
- Return exactly a list of integers.
- Input size limits: |a| <= 1200, |b| <= 1200, |queries| <= 1200, indices in [-10^9, 10^9], coefficients in [-10^6, 10^6].
- The largest allowed inputs must be solved in about a second.

Worked example:
a = {1: 2, 3: 1}
b = {0: 5, 2: 3}
queries = [[1, 4], [5, 5]]
Convolution values: index 1 -> 10, index 3 -> 11, index 5 -> 3.
Return [21, 3].
'''

ENTRY = "sparse_convolution_count_range_query"

def brute(a, b, queries):
    out = []
    for q in queries:
        lo, hi = q
        total = 0
        for i, ai in a.items():
            for j, bj in b.items():
                x = i + j
                if lo <= x <= hi:
                    total += ai * bj
        out.append(total)
    return out

def gen_small(rng):
    tuples = [
        ({}, {}, []),
        ({}, {1: 2}, [[0, 10]]),
        ({1: 2}, {}, [[0, 10]]),
        ({0: 1}, {0: 1}, [[0, 0]]),
        ({5: 3}, {7: 4}, [[12, 12]]),
        ({-2: 2}, {3: 5}, [[0, 1]]),
        ({1: 1, 2: 1}, {1: 1, 2: 1}, [[2, 4]]),
        ({1: 1, 2: 1}, {1: 1, 2: 1}, [[3, 3]]),
        ({0: 0}, {0: 0}, [[0, 0]]),
        ({10: 1}, {-10: 1}, [[0, 0], [1, 10]]),
        ({-5: 2, 5: 3}, {-5: 4, 5: 6}, [[-10, 10]]),
        ({0: 1, 10: 2}, {0: 3, 10: 4}, [[0, 20], [5, 15]]),
    ]
    for _ in range(18):
        n = rng.randint(0, 3)
        m = rng.randint(0, 3)
        a = {k: rng.randint(-2, 2) for k in rng.sample(range(-2, 3), n)}
        b = {k: rng.randint(-2, 2) for k in rng.sample(range(-2, 3), m)}
        queries = []
        for _ in range(rng.randint(0, 3)):
            lo = rng.randint(-4, 4)
            hi = lo + rng.randint(0, 4)
            queries.append([lo, hi])
        tuples.append((a, b, queries))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = m = q = 1200
        a = {k: rng.randint(-5, 5) for k in rng.sample(range(-500000, 500000), n)}
        b = {k: rng.randint(-5, 5) for k in rng.sample(range(-500000, 500000), m)}
        queries = []
        for _ in range(q):
            lo = rng.randint(-1000000, 1000000)
            hi = lo + rng.randint(0, 2000000)
            queries.append([lo, hi])
        tuples.append((a, b, queries))
    return tuples
