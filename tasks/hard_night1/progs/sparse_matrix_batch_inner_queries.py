import random

SPEC = '''
sparse_matrix_batch_inner_queries(n_rows, n_cols, entries, vectors, queries)

You are given a sparse matrix A of shape n_rows by n_cols and several dense vectors B_0, ..., B_{m-1}, each of length n_cols.

Arguments:
- n_rows and n_cols are positive integers.
- entries is a list of (row, col, value) triples. row and col are 0-based. Each (row, col) appears at most once. value is an integer.
- vectors is a list of m dense vectors, each a list of n_cols integers.
- queries is a list of (i, j) pairs. i is a row index in [0, n_rows), j is a vector index in [0, m). Queries may repeat.

Return a list of integers, one per query, in the same order. For query (i, j), return sum over entries (i, c, v) of v * vectors[j][c]. If row i has no entries, return 0.

Rules:
- Use exact integer arithmetic.
- Do not mutate the inputs.
- Input sizes: n_rows <= 100, n_cols <= 5000, total entries <= 200000, m <= 20, len(queries) <= 500000, and all values and vector entries are integers in [-1000000000, 1000000000]. The solution must handle the largest sizes in about a second.
- Queries may repeat; duplicate queries must produce equal answers.

Worked example:
sparse_matrix_batch_inner_queries(2, 3, [(0, 1, 2), (1, 0, 3), (1, 2, -1)], [[10, 20, 30], [1, 2, 4]], [(0, 0), (1, 0), (1, 1), (0, 1)])
returns [40, 0, -1, 4].
'''

ENTRY = "sparse_matrix_batch_inner_queries"

def brute(n_rows, n_cols, entries, vectors, queries):
    rows = [[] for _ in range(n_rows)]
    for row, col, value in entries:
        rows[row].append((col, value))
    answers = []
    for i, j in queries:
        vec = vectors[j]
        total = 0
        for col, value in rows[i]:
            total += value * vec[col]
        answers.append(total)
    return answers

def gen_small(rng):
    cases = [
        (1, 1, [], [[5]], [(0, 0)]),
        (1, 1, [(0, 0, 7)], [[6]], [(0, 0)]),
        (1, 2, [(0, 1, 3)], [[7, 4]], [(0, 0)]),
        (2, 2, [(0, 0, 1), (1, 1, 2)], [[1, 2], [3, 4]], [(0, 0), (1, 0), (0, 1), (1, 1)]),
        (1, 3, [(0, 0, 1), (0, 1, 2), (0, 2, 3)], [[10, 20, 30]], [(0, 0)]),
        (1, 2, [(0, 0, -2), (0, 1, 5)], [[4, -1]], [(0, 0)]),
        (1, 2, [(0, 0, 1000000000), (0, 1, -1000000000)], [[2, 3]], [(0, 0)]),
        (1, 2, [(0, 0, 5)], [[1, 2]], [(0, 0), (0, 0), (0, 0)]),
        (1, 2, [(0, 0, 5)], [[1, 2]], []),
        (2, 2, [], [[1, 2], [3, 4]], [(0, 0), (1, 1)]),
        (1, 1, [(0, 0, 0)], [[9]], [(0, 0)]),
        (1, 3, [(0, 0, 1), (0, 2, 1)], [[1, 2, 3], [4, 5, 6]], [(0, 0), (0, 1)]),
        (2, 2, [(0, 0, 1), (1, 0, 1)], [[2, 3]], [(0, 0), (1, 0)]),
        (1, 4, [(0, 0, 1), (0, 1, 2), (0, 2, 3), (0, 3, 4)], [[1, 1, 1, 1]], [(0, 0)]),
        (1, 2, [(0, 0, 2), (0, 1, 2)], [[3, 4]], [(0, 0)]),
    ]
    while len(cases) < 25:
        n_rows = rng.randint(1, 3)
        n_cols = rng.randint(1, 4)
        m = rng.randint(1, 3)
        entries = []
        for r in range(n_rows):
            for c in range(n_cols):
                if rng.random() < 0.35:
                    entries.append((r, c, rng.randint(-5, 5)))
        vectors = [[rng.randint(-5, 5) for _ in range(n_cols)] for _ in range(m)]
        queries = [(rng.randrange(n_rows), rng.randrange(m)) for _ in range(rng.randint(0, 6))]
        cases.append((n_rows, n_cols, entries, vectors, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n_rows = 100
        n_cols = 5000
        nnz_per_row = 2000
        m = 20
        entries = []
        for r in range(n_rows):
            cols = rng.sample(range(n_cols), nnz_per_row)
            for c in cols:
                entries.append((r, c, rng.randint(-1000000000, 1000000000)))
        vectors = [[rng.randint(-1000000000, 1000000000) for _ in range(n_cols)] for _ in range(m)]
        unique_pairs = [(i, j) for i in range(10) for j in range(5)]
        queries = [rng.choice(unique_pairs) for _ in range(500000)]
        cases.append((n_rows, n_cols, entries, vectors, queries))
    return cases
