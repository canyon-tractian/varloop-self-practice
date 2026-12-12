SPEC = '''sparse_table_range_gcd_and_min(arr, queries)

Given a non-empty? no: possibly empty integer array `arr` and a list of inclusive 0-based query intervals `queries`, return a list containing one `(gcd, minimum)` tuple for each query, in the same order.

Signature:
    sparse_table_range_gcd_and_min(arr, queries)

Arguments:
    arr: list of integers, 0 <= len(arr) <= 120000. Each value is an integer in [0, 10**9].
    queries: list of two-element lists `[l, r]`, 0 <= len(queries) <= 120000.
        Every query satisfies 0 <= l <= r < len(arr). If arr is empty, queries must be empty.

Return value:
    list of tuples `(g, m)`, where for query `[l, r]`:
        g = gcd(arr[l], arr[l+1], ..., arr[r])
        m = min(arr[l], arr[l+1], ..., arr[r])
    The list has the same length as queries.

Rules:
    Use math.gcd semantics: gcd(0, x) = x and gcd(0, 0) = 0.
    Do not modify arr or queries.
    The solution must handle the largest allowed sizes in about one second.

Worked example:
    arr = [12, 18, 6, 9]
    queries = [[0, 2], [1, 3], [2, 2]]
    returns [(6, 6), (3, 6), (6, 6)]
'''

ENTRY = "sparse_table_range_gcd_and_min"

def brute(arr, queries):
    result = []
    for query in queries:
        l, r = query
        sub = arr[l:r + 1]
        g = 0
        for x in sub:
            g = math.gcd(g, x)
        result.append((g, min(sub)))
    return result

def gen_small(rng):
    cases = [
        ([], []),
        ([5], [[0, 0]]),
        ([0, 0, 0], [[0, 2]]),
        ([7, 7, 7], [[0, 2]]),
        ([12, 18, 6, 9], [[0, 2], [1, 3], [2, 2]]),
        ([0, 5, 0], [[0, 2]]),
        ([1, 2, 3, 4], [[0, 3]]),
        ([9, 6, 15], [[0, 2]]),
        ([100, 200, 300], [[0, 2]]),
        ([2, 4, 8, 16], [[0, 3]]),
        ([6, 10, 15], [[0, 2]]),
        ([0], [[0, 0]]),
        ([13, 17, 19], [[0, 2]]),
        ([8, 12, 20], [[0, 2]]),
        ([1, 1, 1, 1], [[0, 3]]),
        ([0, 0, 5], [[0, 2]]),
        ([14, 21, 28], [[0, 2]]),
        ([2, 6, 10, 14], [[0, 3]]),
        ([9, 15, 21], [[0, 2]]),
        ([4, 8, 12, 16], [[0, 3]]),
        ([5, 10, 15, 20], [[0, 3]]),
        ([2, 3, 5, 7], [[0, 3]]),
        ([6, 9, 12, 15], [[0, 3]]),
        ([1, 2, 4, 8, 16], [[0, 4]]),
        ([0, 1, 0, 1], [[0, 3]]),
        ([3, 6, 9, 12, 15], [[0, 4]]),
    ]
    while len(cases) < 25:
        n = rng.randint(0, 6)
        arr = [rng.choice([0, 1, 2, 3, 4, 6, 9, 12, 18, 25]) for _ in range(n)]
        queries = []
        if n > 0:
            for _ in range(rng.randint(0, 5)):
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                queries.append([l, r])
        cases.append((arr, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 120000
        arr = [rng.randint(0, 10 ** 9) for _ in range(n)]
        queries = []
        for _ in range(120000):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            queries.append([l, r])
        cases.append((arr, queries))
    return cases
