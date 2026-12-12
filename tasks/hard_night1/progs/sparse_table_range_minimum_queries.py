SPEC = '''
sparse_table_range_minimum_queries(values, queries)

Preprocess a list once and answer many range-minimum queries efficiently.

Arguments:
- values: a list of n integers, where 0 <= n <= 100000 and every value is in [-1000000000, 1000000000].
- queries: a list of m pairs (l, r), where 0 <= m <= 100000 and each pair satisfies 0 <= l <= r < n. Ranges are inclusive.

Return value:
- A list of length m containing the minimum value of values[l:r+1] for each query, in the same order as queries.

Rules:
- If values is empty, queries must be empty and the function returns [].
- If values has one element, every valid query is (0, 0) and returns that element.
- Ties in minimum values are not an issue because only the minimum value is returned.
- The solution must handle the largest allowed inputs in about one second.

Worked example:
values = [4, 2, 7, 1, 3]
queries = [(0, 4), (1, 3), (2, 2), (3, 4)]
returns = [1, 1, 7, 1]
'''

ENTRY = "sparse_table_range_minimum_queries"

def brute(values, queries):
    result = []
    for l, r in queries:
        result.append(min(values[l:r + 1]))
    return result

def gen_small(rng):
    cases = [
        ([], []),
        ([5], [(0, 0)]),
        ([3, 1, 2], [(0, 2), (0, 0), (1, 1), (2, 2), (0, 1), (1, 2)]),
        ([7, 7, 7], [(0, 2), (0, 1), (1, 2)]),
        ([-100, -50, -200, 10], [(0, 3), (0, 1), (2, 2), (1, 2)]),
        ([1000000000, -1000000000, 0], [(0, 2), (0, 1), (1, 2)]),
        ([1], [(0, 0)]),
        ([4, 2, 4, 2, 4], [(0, 4), (0, 2), (1, 3), (2, 4)]),
        ([9, 8, 7, 6, 5], [(0, 4), (2, 4), (0, 0)]),
        ([5, 5, 1, 5, 5], [(0, 4), (0, 2), (2, 4), (1, 3)]),
    ]
    for _ in range(20):
        n = rng.randint(1, 7)
        values = [rng.randint(-20, 20) for _ in range(n)]
        m = rng.randint(0, 6)
        queries = []
        for _ in range(m):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            queries.append((l, r))
        cases.append((values, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 100000
        values = [rng.randint(-1000000000, 1000000000) for _ in range(n)]
        m = 100000
        queries = []
        for _ in range(m):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            queries.append((l, r))
        cases.append((values, queries))
    return cases
