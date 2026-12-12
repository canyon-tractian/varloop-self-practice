SPEC = '''
torus_kth_neighbor_query_batch(points, queries, k, circumference)

You are given points on a 1D torus of circumference `circumference` and query points on the same torus. Coordinates are in [0, circumference). The distance between two coordinates `a` and `b` on the torus is:

    d = abs(a - b)
    d = min(d, circumference - d)

For each query, compute the distance to every point, counting duplicate points separately. Return the kth smallest distance, using 1-based indexing. If k == 0, return 0.0 for that query. If k > len(points), return None for that query. Ties do not need special handling; return the distance value.

Return a list with one value per query, in the same order as `queries`.

Input limits: len(points) and len(queries) are at most 20000, k is between 0 and len(points), circumference is a positive number at most 10^9, and coordinates are within [0, circumference). A correct solution must handle the largest sizes in about a second.

Worked example:
    points = [0, 10, 20]
    queries = [5, 15]
    k = 2
    circumference = 30
    distances from query 5 are [5, 5, 15], so the 2nd smallest is 5.
    distances from query 15 are [15, 5, 5], so the 2nd smallest is 5.
    return [5.0, 5.0]
'''

ENTRY = "torus_kth_neighbor_query_batch"

def brute(points, queries, k, circumference):
    n = len(points)
    out = []
    for q in queries:
        if k == 0:
            out.append(0.0)
            continue
        if k > n:
            out.append(None)
            continue
        ds = []
        for p in points:
            d = abs(q - p)
            d = min(d, circumference - d)
            ds.append(d)
        ds.sort()
        out.append(float(ds[k - 1]))
    return out

def gen_small(rng):
    tuples = [
        ([], [], 0, 10.0),
        ([], [1.0], 0, 10.0),
        ([], [1.0], 1, 10.0),
        ([5.0], [5.0], 1, 10.0),
        ([5.0], [5.0], 2, 10.0),
        ([0.0, 5.0, 9.0], [5.0], 2, 10.0),
        ([0.0, 5.0, 5.0], [0.0], 2, 10.0),
        ([0.0, 5.0], [0.0], 2, 10.0),
        ([0.0, 9.0], [0.5], 2, 10.0),
        ([0.0, 5.0, 9.0], [0.0, 9.0], 3, 10.0),
        ([2.0, 7.0], [4.5], 1, 10.0),
        ([1.0, 2.0, 3.0], [2.0], 3, 10.0),
        ([0.0, 4.0, 6.0], [5.0], 2, 10.0),
        ([0.0, 1.0, 2.0, 3.0], [2.5], 4, 10.0),
        ([0.0, 9.0], [0.0], 2, 10.0),
        ([1.0], [2.0], 0, 10.0),
        ([1.0], [2.0], 2, 10.0),
        ([3.0, 3.0], [0.0], 2, 10.0),
        ([9.5], [0.0], 1, 10.0),
        ([0.0, 0.5], [0.25], 2, 1.0),
    ]
    for _ in range(20):
        n = rng.randint(0, 5)
        m = rng.randint(0, 5)
        c = rng.choice([1.0, 2.0, 5.0, 10.0, 100.0])
        points = [rng.uniform(0.0, c) for _ in range(n)]
        queries = [rng.uniform(0.0, c) for _ in range(m)]
        k = rng.randint(0, n)
        tuples.append((points, queries, k, c))
    return tuples

def gen_large(rng):
    c = 10 ** 9
    n = 20000
    m = 20000
    points = [rng.randint(0, c - 1) for _ in range(n)]
    queries = [rng.randint(0, c - 1) for _ in range(m)]
    return [
        (points, queries, 1, c),
        (points, queries, 100, c),
        (points, queries, n, c),
    ]
