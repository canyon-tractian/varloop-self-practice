SPEC = '''
range_xor_less_than_count_hierarchical(grid, queries)

grid is a list of n rows, each row a list of m integers. All values are in [0, 2^20 - 1].
queries is a list of tuples (r1, c1, r2, c2, t), using 0-based inclusive row/column bounds, where 0 <= r1 <= r2 < n, 0 <= c1 <= c2 < m, and t is an integer threshold.
For each query, consider all unordered pairs of distinct positions inside the rectangle. Let x and y be the two grid values. Count the pair iff (x XOR y) < t. If t <= 0, the count is 0.
Return a list of integers, one per query, in the same order as queries.

Limits: n and m are at most 240, so at most 57,600 cells; queries has at most 800 tuples; values are at most 2^20 - 1. A correct solution must finish all three large generated cases in about a second.

Worked example:
grid = [[1, 2], [3, 4]]
queries = [(0, 0, 1, 1, 4), (0, 0, 1, 1, 3)]
Return [3, 2].
'''

ENTRY = "range_xor_less_than_count_hierarchical"

def brute(grid, queries):
    values = [row for row in grid]
    n = len(values)
    m = len(values[0]) if n else 0
    out = []
    for q in queries:
        r1, c1, r2, c2, t = q
        vals = []
        for r in range(r1, r2 + 1):
            for c in range(c1, c2 + 1):
                vals.append(values[r][c])
        cnt = 0
        for i in range(len(vals)):
            for j in range(i + 1, len(vals)):
                if (vals[i] ^ vals[j]) < t:
                    cnt += 1
        out.append(cnt)
    return out

def gen_small(rng):
    cases = [
        ([], []),
        ([[5]], [(0, 0, 0, 0, 1)]),
        ([[5]], [(0, 0, 0, 0, 0)]),
        ([[5, 5]], [(0, 0, 0, 1, 1)]),
        ([[1, 2]], [(0, 0, 0, 1, 2)]),
        ([[1, 2]], [(0, 0, 0, 1, 3)]),
        ([[1, 2]], [(0, 0, 0, 1, 4)]),
        ([[3, 3, 3]], [(0, 0, 0, 2, 1)]),
        ([[1, 2, 3]], [(0, 0, 0, 2, 2)]),
        ([[1, 2, 3]], [(0, 0, 0, 2, 3)]),
        ([[7, 8, 9, 10]], [(0, 0, 0, 3, 16)]),
        ([[1, 2], [3, 4]], [(0, 0, 1, 1, 4), (0, 0, 1, 1, 3)]),
        ([[1, 2], [2, 1]], [(0, 0, 1, 1, 1)]),
        ([[1, 2, 3], [4, 5, 6]], [(0, 0, 0, 1, 100)]),
        ([[1, 2, 3], [4, 5, 6]], [(0, 0, 1, 2, -5)]),
        ([[9]], [(0, 0, 0, 0, 100)]),
        ([[0, 0, 0]], [(0, 0, 0, 2, 1)]),
        ([[15, 14, 13, 12]], [(0, 0, 0, 3, 1)]),
    ]
    for _ in range(25):
        n = rng.randint(1, 3)
        m = rng.randint(1, 3)
        grid = [[rng.randint(0, 7) for _ in range(m)] for _ in range(n)]
        queries = []
        for _ in range(rng.randint(1, 3)):
            r1 = rng.randint(0, n - 1)
            r2 = rng.randint(r1, n - 1)
            c1 = rng.randint(0, m - 1)
            c2 = rng.randint(c1, m - 1)
            t = rng.randint(-1, 20)
            queries.append((r1, c1, r2, c2, t))
        cases.append((grid, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 240
        m = 240
        grid = [[rng.randint(0, (1 << 20) - 1) for _ in range(m)] for _ in range(n)]
        queries = []
        for _ in range(800):
            r1 = rng.randint(0, n - 1)
            r2 = rng.randint(r1, n - 1)
            c1 = rng.randint(0, m - 1)
            c2 = rng.randint(c1, m - 1)
            t = rng.randint(0, (1 << 20) + 5)
            queries.append((r1, c1, r2, c2, t))
        cases.append((grid, queries))
    return cases
