SPEC = '''
staircase_gcd_path_cost(n, grid, target_gcd)

grid is a staircase list of rows: row i has i + 1 cells, for i = 0, 1, ..., n.
The source is grid[0][0]; the sink is grid[n][n].
From cell (i, j), a path may move to (i + 1, j) or (i + 1, j + 1).
The cost of a path is the sum of the weights of all cells visited, including source and sink.
The gcd of a path is the gcd of the weights of all cells visited.
Return the minimum cost of a path whose gcd equals target_gcd, or -1 if no such path exists.

Input limits: 0 <= n <= 240; every weight is an integer from 1 to 12; target_gcd is an integer from 1 to 12.
The largest inputs must be handled in about one second.

Worked example:
n = 2
grid = [[2], [4, 6], [8, 10, 12]]
target_gcd = 2
The path 2 -> 4 -> 8 has cost 14 and gcd 2, and no cheaper valid path exists, so the return value is 14.
'''

ENTRY = "staircase_gcd_path_cost"


def brute(n, grid, target_gcd):
    INF = float("inf")

    def dfs(i, j, cost, current_gcd):
        if i == n:
            return cost if current_gcd == target_gcd else INF
        best = INF
        for dj in (0, 1):
            ni, nj = i + 1, j + dj
            w = grid[ni][nj]
            best = min(best, dfs(ni, nj, cost + w, math.gcd(current_gcd, w)))
        return best

    if n == 0:
        w = grid[0][0]
        return w if w == target_gcd else -1
    ans = dfs(0, 0, grid[0][0], grid[0][0])
    return -1 if ans == INF else ans


def gen_small(rng):
    return [
        (0, [[9]], 9),
        (0, [[9]], 1),
        (1, [[2], [4, 8]], 2),
        (1, [[2], [4, 8]], 4),
        (1, [[3], [6, 9]], 3),
        (1, [[1], [5, 7]], 1),
        (2, [[1], [2, 3], [4, 5, 6]], 1),
        (2, [[2], [2, 2], [4, 4, 4]], 2),
        (2, [[6], [3, 9], [12, 15, 18]], 3),
        (2, [[12], [6, 4], [12, 8, 4]], 4),
        (2, [[5], [10, 15], [20, 25, 30]], 5),
        (2, [[7], [14, 21], [28, 35, 42]], 7),
        (3, [[2], [4, 6], [8, 10, 12], [16, 20, 24, 28]], 2),
        (3, [[6], [3, 9], [12, 15, 18], [24, 30, 36, 42]], 3),
        (3, [[1], [2, 3], [4, 5, 6], [7, 8, 9, 10]], 1),
        (3, [[2], [4, 6], [8, 10, 12], [16, 20, 24, 28]], 4),
        (3, [[4], [8, 12], [16, 20, 24], [32, 36, 40, 44]], 4),
        (3, [[2], [4, 6], [8, 10, 12], [16, 20, 24, 28]], 6),
        (3, [[6], [3, 9], [12, 15, 18], [24, 30, 36, 42]], 6),
        (3, [[6], [6, 6], [6, 6, 6], [6, 6, 6, 6]], 6),
        (3, [[1], [1, 1], [1, 1, 1], [1, 1, 1, 1]], 1),
        (3, [[2], [2, 2], [2, 2, 2], [2, 2, 2, 2]], 2),
        (3, [[3], [3, 3], [3, 3, 3], [3, 3, 3, 3]], 1),
        (3, [[4], [4, 4], [4, 4, 4], [4, 4, 4, 4]], 2),
        (3, [[5], [10, 15], [20, 25, 30], [40, 50, 60, 70]], 5),
        (3, [[7], [14, 21], [28, 35, 42], [56, 70, 84, 98]], 7),
        (3, [[2], [4, 6], [8, 10, 12], [16, 20, 24, 28]], 1),
        (3, [[2], [3, 6], [5, 10, 12], [7, 20, 24, 28]], 1),
        (3, [[2], [3, 6], [5, 10, 12], [7, 20, 24, 28]], 2),
        (3, [[2], [3, 6], [5, 10, 12], [7, 20, 24, 28]], 3),
    ]


def gen_large(rng):
    out = []
    for _ in range(3):
        n = 240
        grid = [
            [rng.randint(1, 12) for _ in range(i + 1)]
            for i in range(n + 1)
        ]
        target = rng.randint(1, 12)
        out.append((n, grid, target))
    return out
