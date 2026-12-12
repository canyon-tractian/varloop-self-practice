SPEC = '''
offline_three_d_dominance_count_batch(points, queries) -> list[int]

You are given a list `points` of 3D integer points and a list `queries` of 3D integer query points.
For each query point `q`, return the number of points `p` in `points` such that `p` is weakly dominated by `q`:
`p[0] <= q[0]`, `p[1] <= q[1]`, and `p[2] <= q[2]`.
Ties count as dominated.

Return a list of integers, one count per query, in the same order as `queries`.

Input limits:
- `0 <= len(points) <= 20000`
- `0 <= len(queries) <= 20000`
- every coordinate is an integer in `[0, 10**9]`
- all queries are answered offline; the solution must handle the largest sizes in about one second.

Worked example:
points = [[1, 2, 3], [2, 2, 1], [2, 1, 2]]
queries = [[2, 2, 2], [1, 1, 1], [3, 3, 3]]
return = [2, 0, 3]
'''

ENTRY = "offline_three_d_dominance_count_batch"

def brute(points, queries):
    result = []
    for q in queries:
        count = 0
        for p in points:
            if p[0] <= q[0] and p[1] <= q[1] and p[2] <= q[2]:
                count += 1
        result.append(count)
    return result

def gen_small(rng):
    cases = [
        ([], []),
        ([], [[1, 2, 3]]),
        ([[1, 2, 3]], []),
        ([[5, 5, 5]], [[5, 5, 5]]),
        ([[5, 5, 5]], [[4, 4, 4]]),
        ([[0, 0, 0]], [[10**9, 10**9, 10**9]]),
        ([[10**9, 10**9, 10**9]], [[0, 0, 0]]),
        ([[1, 1, 1], [1, 1, 1], [2, 2, 2]], [[1, 1, 1], [2, 2, 2]]),
        ([[1, 2, 3], [2, 1, 3], [2, 2, 1]], [[2, 2, 2]]),
        ([[0, 5, 9], [5, 0, 9], [9, 5, 0]], [[9, 9, 9]]),
        ([[3, 3, 3], [3, 3, 2], [3, 2, 3], [2, 3, 3]], [[3, 3, 3]]),
        ([[2, 2, 2]], [[1, 1, 1], [2, 2, 2], [3, 3, 3]]),
    ]
    while len(cases) < 25:
        n = rng.randint(0, 5)
        m = rng.randint(0, 5)
        points = [[rng.randint(0, 3), rng.randint(0, 3), rng.randint(0, 3)] for _ in range(n)]
        queries = [[rng.randint(0, 3), rng.randint(0, 3), rng.randint(0, 3)] for _ in range(m)]
        cases.append((points, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        points = [[rng.randint(0, 10**9), rng.randint(0, 10**9), rng.randint(0, 10**9)] for _ in range(20000)]
        queries = [[rng.randint(0, 10**9), rng.randint(0, 10**9), rng.randint(0, 10**9)] for _ in range(20000)]
        cases.append((points, queries))
    return cases
