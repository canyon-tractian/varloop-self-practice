SPEC = '''
convex_hull_offline_query_batch_v2(lines, queries)

Task:
- `lines` is a list of `[m, b]` pairs, representing the line `y = m*x + b`.
- `queries` is a list of `[x, s]` pairs. The `s` values in `queries` are nondecreasing.
- For each query `[x, s]`, consider only lines with slope `m <= s`.
- Return the minimum `y` value at `x` among those lines.
- If no line satisfies `m <= s`, return `None` for that query.
- Return a list with one entry per query, in the same order as `queries`.

Rules:
- All slopes, intercepts, query `x` values, and query guards `s` are integers.
- `0 <= len(lines) <= 200000`.
- `0 <= len(queries) <= 200000`.
- `-1000000000 <= m, b, x, s <= 1000000000`.
- The `s` values in `queries` are nondecreasing.
- The solution must handle the largest sizes in about a second.

Worked example:
lines = [[1, 0], [2, -3], [3, 10]]
queries = [[0, 2], [1, 2], [10, 1]]
returns [-3, -1, 10]
'''

ENTRY = "convex_hull_offline_query_batch_v2"

def brute(lines, queries):
    result = []
    for x, s in queries:
        best = None
        for m, b in lines:
            if m <= s:
                y = m * x + b
                if best is None or y < best:
                    best = y
        result.append(best)
    return result

def gen_small(rng):
    cases = [
        ([], []),
        ([], [[0, 0], [1, 1]]),
        ([[1, 2]], [[5, 1]]),
        ([[1, 2]], [[5, 0]]),
        ([[2, 0], [2, -5]], [[3, 2]]),
        ([[1, 0], [1, 0]], [[4, 1]]),
        ([[-1000000000, 1000000000], [1000000000, -1000000000]], [[0, 0]]),
        ([[0, 5]], [[100, 0]]),
        ([[-5, 100], [-1, 0], [0, -100]], [[10, -1]]),
        ([[1, 0], [2, -10], [3, 0]], [[0, 3], [10, 3]]),
    ]
    for _ in range(20):
        n = rng.randint(0, 5)
        q = rng.randint(0, 5)
        lines = [[rng.randint(-5, 5), rng.randint(-20, 20)] for _ in range(n)]
        s_vals = sorted(rng.randint(-5, 5) for _ in range(q))
        queries = [[rng.randint(-10, 10), s] for s in s_vals]
        cases.append((lines, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        q = 200000
        lines = [[rng.randint(-1000000000, 1000000000), rng.randint(-1000000000, 1000000000)] for _ in range(n)]
        s_vals = sorted(rng.randint(-1000000000, 1000000000) for _ in range(q))
        queries = [[rng.randint(-1000000000, 1000000000), s] for s in s_vals]
        cases.append((lines, queries))
    return cases
