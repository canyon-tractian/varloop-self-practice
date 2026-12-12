SPEC = '''
fenwick_2d_prefix_sum_queries(n, m, operations)

Maintain an n by m grid initialized to zeros. Apply operations in order.

Each operation is a list:
- ["update", r, c, delta]: add delta to grid[r][c].
- ["query", r, c]: append the sum of grid[i][j] for all 0 <= i <= r and 0 <= j <= c to the output.

Return a list of integers: the results of all query operations, in the order they appear.

Constraints:
- 1 <= n, m <= 1000.
- 0 <= len(operations) <= 24000.
- For update/query, 0 <= r < n and 0 <= c < m.
- delta is an integer between -1000000000 and 1000000000 inclusive.
- The solution must handle the largest sizes in about a second.

Worked example:
fenwick_2d_prefix_sum_queries(2, 2, [["update", 0, 0, 3], ["update", 1, 1, 4], ["query", 0, 0], ["query", 1, 1]])
returns [3, 7].
'''

ENTRY = "fenwick_2d_prefix_sum_queries"

def brute(n, m, operations):
    grid = [[0 for _ in range(m)] for _ in range(n)]
    out = []
    for op in operations:
        if op[0] == "update":
            _, r, c, delta = op
            grid[r][c] += delta
        elif op[0] == "query":
            _, r, c = op
            total = 0
            for i in range(r + 1):
                row = grid[i]
                for j in range(c + 1):
                    total += row[j]
            out.append(total)
        else:
            raise ValueError("unknown operation")
    return out

def gen_small(rng):
    small = [
        (1, 1, []),
        (1, 1, [["query", 0, 0]]),
        (1, 1, [["update", 0, 0, 0], ["query", 0, 0]]),
        (1, 1, [["update", 0, 0, 1000000000], ["query", 0, 0]]),
        (1, 1, [["update", 0, 0, -1000000000], ["query", 0, 0]]),
        (2, 2, [["update", 0, 0, 1], ["update", 1, 1, 2], ["query", 1, 1], ["query", 0, 0], ["query", 1, 0], ["query", 0, 1]]),
        (2, 3, [["update", 0, 0, 5], ["update", 1, 2, 7], ["query", 1, 2], ["query", 0, 1]]),
        (3, 3, [["update", 1, 1, -4], ["query", 2, 2], ["query", 0, 0], ["query", 1, 1]]),
        (2, 2, [["update", 0, 0, 5], ["update", 0, 0, -2], ["query", 1, 1]]),
        (1, 5, [["update", 0, 4, 9], ["query", 0, 4], ["query", 0, 3]]),
        (5, 1, [["update", 4, 0, 9], ["query", 4, 0], ["query", 3, 0]]),
        (2, 2, [["query", 1, 1], ["update", 1, 1, 6], ["query", 1, 1]]),
        (2, 2, [["update", 0, 0, 1], ["update", 0, 1, 2], ["update", 1, 0, 3], ["update", 1, 1, 4], ["query", 0, 0], ["query", 0, 1], ["query", 1, 0], ["query", 1, 1]]),
        (3, 2, [["update", 2, 1, -7], ["query", 2, 1], ["query", 1, 1], ["query", 2, 0]]),
        (4, 4, [["update", i % 4, j % 4, ((i + j) % 3) - 1] for i in range(4) for j in range(4)] + [["query", 3, 3]]),
    ]
    for _ in range(24):
        n = rng.randint(1, 3)
        m = rng.randint(1, 3)
        ops = []
        for _ in range(rng.randint(0, 9)):
            if rng.random() < 0.5:
                ops.append(["update", rng.randint(0, n - 1), rng.randint(0, m - 1), rng.randint(-25, 25)])
            else:
                ops.append(["query", rng.randint(0, n - 1), rng.randint(0, m - 1)])
        small.append((n, m, ops))
    return small

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 1000
        m = 1000
        ops = []
        for i in range(24000):
            if i % 2 == 0:
                ops.append(["update", rng.randint(0, n - 1), rng.randint(0, m - 1), rng.randint(-1000000000, 1000000000)])
            else:
                ops.append(["query", rng.randint(0, n - 1), rng.randint(0, m - 1)])
        cases.append((n, m, ops))
    return cases
