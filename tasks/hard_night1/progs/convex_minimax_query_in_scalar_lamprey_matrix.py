SPEC = '''
convex_minimax_query_in_scalar_lamprey_matrix(midpoints, queries)

midpoints is a square n x n list of lists of finite ints/floats. Think of it as n*n cells in row-major order, cell index s = i*n + j holding midpoints[i][j].

queries is a list of tuples (i, j, k), where 0 <= i < n, 0 <= j < n, and 1 <= k <= n*n. For each query, take the k cells in row-major order starting at cell (i, j), moving right within a row, then continuing from column 0 of the next row, and wrapping around to cell (0, 0) after the last cell. Let vals be the k midpoint values in that order.

Define phi(t) = 0 if t <= 1, otherwise 2*(t - 1).

For each query return (mn, cost), where mn = min(vals) and cost = sum(phi(v - mn) for v in vals). Return a list of these tuples, one per query, in query order.

Limits: n <= 200, len(queries) <= 2000, 1 <= k <= n*n. The solution must handle the largest sizes in about a second.

Worked example:
midpoints = [[1, 2], [3, 4]]
queries = [(0, 0, 2), (1, 1, 2)]
returns [(1, 0), (1, 4)]
'''

ENTRY = "convex_minimax_query_in_scalar_lamprey_matrix"

def brute(midpoints, queries):
    n = len(midpoints)
    total = n * n
    cells = [midpoints[i // n][i % n] for i in range(total)]

    def phi(t):
        return 0 if t <= 1 else 2 * (t - 1)

    answers = []
    for query in queries:
        i, j, k = query
        start = i * n + j
        vals = [cells[(start + offset) % total] for offset in range(k)]
        mn = min(vals)
        cost = sum(phi(v - mn) for v in vals)
        answers.append((mn, cost))
    return answers

def gen_small(rng):
    cases = [
        ([[5]], [(0, 0, 1)]),
        ([[-2]], [(0, 0, 1)]),
        ([[0]], [(0, 0, 1)]),
        ([[1, 2], [3, 4]], [(0, 0, 1)]),
        ([[1, 2], [3, 4]], [(0, 0, 2)]),
        ([[1, 2], [3, 4]], [(0, 0, 4)]),
        ([[1, 2], [3, 4]], [(1, 1, 2)]),
        ([[2, 2], [2, 2]], [(0, 0, 4)]),
        ([[5, -10], [7, -10]], [(0, 0, 4)]),
        ([[0, 100], [100, 0]], [(0, 0, 4)]),
        ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], [(0, 0, 9)]),
        ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], [(2, 2, 2)]),
        ([[9, 8, 7], [6, 5, 4], [3, 2, 1]], [(0, 0, 9)]),
        ([[1, 1, 1], [1, 1, 1], [1, 1, 1]], [(0, 0, 9)]),
        ([[0, 1, 2], [3, 4, 5], [6, 7, 8]], [(0, 0, 3), (0, 1, 3), (1, 0, 3), (2, 2, 3)]),
        ([[-100, -99, -98], [-97, -96, -95], [-94, -93, -92]], [(0, 0, 9)]),
        ([[100, 99, 98], [97, 96, 95], [94, 93, 92]], [(0, 0, 9)]),
        ([[1, 2], [3, 4]], [(0, 0, 1), (0, 1, 1), (1, 0, 1), (1, 1, 1), (0, 0, 4)]),
        ([[5, 1, 5], [1, 5, 1], [5, 1, 5]], [(0, 0, 9), (0, 1, 8), (1, 1, 7)]),
        ([[0, 2, 0], [2, 0, 2], [0, 2, 0]], [(0, 0, 9), (0, 1, 9), (1, 1, 9)]),
        ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], [(0, 0, 5), (1, 1, 5), (2, 2, 5)]),
        ([[4, 4, 4], [4, 4, 4], [4, 4, 4]], [(0, 0, 9)]),
        ([[0, 0, 0], [0, 0, 0], [0, 0, 1]], [(0, 0, 9), (2, 2, 1), (2, 2, 3)]),
        ([[1, 0, 1], [0, 1, 0], [1, 0, 1]], [(0, 0, 9), (0, 1, 9), (1, 1, 9)]),
        ([[2, 2, 2], [2, 2, 2], [2, 2, 3]], [(0, 0, 9), (2, 2, 1), (2, 2, 3)]),
    ]
    for _ in range(8):
        n = rng.choice([1, 2, 3])
        total = n * n
        midpoints = [[rng.randint(-3, 3) for _ in range(n)] for _ in range(n)]
        queries = []
        for _ in range(rng.randint(1, 3)):
            queries.append((rng.randrange(n), rng.randrange(n), rng.randint(1, total)))
        cases.append((midpoints, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200
        total = n * n
        midpoints = [[rng.randint(-1000, 1000) for _ in range(n)] for _ in range(n)]
        queries = []
        for _ in range(1500):
            queries.append((rng.randrange(n), rng.randrange(n), rng.randint(1, total)))
        cases.append((midpoints, queries))
    return cases
