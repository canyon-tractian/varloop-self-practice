SPEC = '''
Task: max_square_all_decrements_query(grid, threshold, ops)

You are given a binary n by m grid and a list of online operations. Coordinates are 0-based and inclusive. grid is a list of n rows, each row a list of m integers 0 or 1. threshold is an integer. ops is a list of tuples (kind, r1, c1, r2, c2), where kind is "toggle", "decrement", or "query", and r1 <= r2 and c1 <= c2.

Maintain two arrays for every cell: parity p (starts as the grid bit) and offset d (starts as 0). The current value of a cell is p + d.
- "toggle" rectangle: flip p to 1-p for every cell in the rectangle. d is unchanged.
- "decrement" rectangle: subtract 1 from d for every cell in the rectangle.
- "query" rectangle: subtract 1 from d for every cell in the rectangle, then append True to the answer iff every cell in the rectangle has value > threshold after that decrement; otherwise append False.

Return a list of booleans, one for each "query" operation, in the order the queries appear.

Limits: 0 <= n,m <= 250, at most 8000 operations, threshold in [-1000, 1000], coordinates valid. The solution must handle the largest sizes in about a second.

Worked example: grid = [[1,0],[0,1]], threshold = -2, ops = [("query",0,0,1,1), ("toggle",0,0,0,1), ("query",0,0,1,1)]. After the first query all d become -1 and values are [[0,-1],[-1,0]], all > -2, so append True. The toggle flips the first row parity to [0,1], giving p = [[0,1],[0,1]] and values [[-1,0],[-1,0]]. The second query subtracts another 1 from d, giving values [[-2,-1],[-2,-1]]; not all are > -2, so append False. Return [True, False].
'''

ENTRY = "max_square_all_decrements_query"

def brute(grid, threshold, ops):
    if not grid:
        return []
    m = len(grid[0])
    if m == 0:
        return []
    p = [[int(grid[i][j]) & 1 for j in range(m)] for i in range(len(grid))]
    d = [[0 for _ in range(m)] for _ in range(len(grid))]
    out = []
    for op in ops:
        kind = op[0]
        r1, c1, r2, c2 = op[1], op[2], op[3], op[4]
        if kind == "toggle":
            for i in range(r1, r2 + 1):
                for j in range(c1, c2 + 1):
                    p[i][j] ^= 1
        elif kind == "decrement":
            for i in range(r1, r2 + 1):
                for j in range(c1, c2 + 1):
                    d[i][j] -= 1
        elif kind == "query":
            for i in range(r1, r2 + 1):
                for j in range(c1, c2 + 1):
                    d[i][j] -= 1
            ok = True
            for i in range(r1, r2 + 1):
                if not ok:
                    break
                for j in range(c1, c2 + 1):
                    if p[i][j] + d[i][j] <= threshold:
                        ok = False
                        break
            out.append(ok)
        else:
            raise ValueError("unknown operation")
    return out

def gen_small(rng):
    return [
        ([], 0, []),
        ([[0]], 0, []),
        ([[1]], 0, []),
        ([[0]], 0, [("query", 0, 0, 0, 0)]),
        ([[1]], 0, [("query", 0, 0, 0, 0)]),
        ([[1]], -1, [("query", 0, 0, 0, 0)]),
        ([[0]], -1, [("query", 0, 0, 0, 0)]),
        ([[1]], -2, [("query", 0, 0, 0, 0)]),
        ([[0, 1], [1, 0]], 0, [("query", 0, 0, 1, 1)]),
        ([[0, 1], [1, 0]], -1, [("query", 0, 0, 1, 1)]),
        ([[1, 1], [1, 1]], -1, [("query", 0, 0, 1, 1)]),
        ([[1, 1], [1, 1]], -2, [("query", 0, 0, 1, 1)]),
        ([[0, 0], [0, 0]], -1, [("query", 0, 0, 1, 1)]),
        ([[0, 0], [0, 0]], -2, [("query", 0, 0, 1, 1)]),
        ([[1, 0], [0, 1]], -2, [("query", 0, 0, 1, 1), ("toggle", 0, 0, 0, 1), ("query", 0, 0, 1, 1)]),
        ([[1, 0], [0, 1]], -1, [("query", 0, 0, 1, 1), ("toggle", 0, 0, 0, 1), ("query", 0, 0, 1, 1)]),
        ([[1, 0], [0, 1]], -2, [("toggle", 0, 0, 1, 1), ("query", 0, 0, 1, 1)]),
        ([[1, 0], [0, 1]], -2, [("decrement", 0, 0, 1, 1), ("query", 0, 0, 1, 1)]),
        ([[1, 0], [0, 1]], -3, [("decrement", 0, 0, 1, 1), ("query", 0, 0, 1, 1)]),
        ([[1, 0], [0, 1]], -2, [("query", 0, 0, 0, 0), ("query", 1, 1, 1, 1)]),
        ([[1, 0], [0, 1]], -2, [("query", 0, 0, 0, 0), ("query", 1, 1, 1, 1)]),
        ([[1, 0], [0, 1]], -2, [("toggle", 0, 0, 0, 0), ("query", 0, 0, 0, 0)]),
        ([[1, 0], [0, 1]], -2, [("toggle", 0, 0, 0, 0), ("toggle", 0, 0, 0, 0), ("query", 0, 0, 0, 0)]),
        ([[1, 0], [0, 1]], -2, [("decrement", 0, 0, 0, 0), ("decrement", 0, 0, 0, 0), ("query", 0, 0, 0, 0)]),
        ([[1, 0], [0, 1]], -3, [("decrement", 0, 0, 0, 0), ("decrement", 0, 0, 0, 0), ("query", 0, 0, 0, 0)]),
        ([[1, 0], [0, 1]], -2, [("query", 0, 0, 0, 0), ("decrement", 1, 1, 1, 1), ("query", 1, 1, 1, 1)]),
        ([[1, 0], [0, 1]], -2, [("query", 0, 0, 0, 0), ("toggle", 1, 1, 1, 1), ("query", 1, 1, 1, 1)]),
        ([[1, 0], [0, 1]], -2, [("query", 0, 0, 1, 1), ("toggle", 0, 0, 1, 1), ("query", 0, 0, 1, 1)]),
        ([[1, 0], [0, 1]], -3, [("query", 0, 0, 1, 1), ("toggle", 0, 0, 1, 1), ("query", 0, 0, 1, 1)]),
        ([[1, 0], [0, 1]], -2, [("query", 0, 0, 1, 1), ("decrement", 0, 0, 1, 1), ("query", 0, 0, 1, 1)])
    ]

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 250
        m = 250
        grid = [[rng.randint(0, 1) for _ in range(m)] for _ in range(n)]
        threshold = rng.randint(-50, 50)
        ops = []
        for _ in range(8000):
            kind = rng.choice(["toggle", "decrement", "query"])
            r1 = rng.randint(0, n - 1)
            r2 = rng.randint(0, n - 1)
            c1 = rng.randint(0, m - 1)
            c2 = rng.randint(0, m - 1)
            r1, r2 = sorted((r1, r2))
            c1, c2 = sorted((c1, c2))
            ops.append((kind, r1, c1, r2, c2))
        cases.append((grid, threshold, ops))
    return cases
