SPEC = '''
stable_pairing_conflict_min_cost(n, cost)

You are given n items and a conflict-cost matrix cost. cost is an n x n list of lists.
The diagonal of cost is ignored. cost must be symmetric: cost[i][j] == cost[j][i].
All off-diagonal entries are nonnegative integers.

If n is odd, return -1. Otherwise, pair up all n items into n/2 disjoint pairs.
Each item may be used at most once. The cost of a pair (i, j) is cost[i][j].
Return the minimum possible sum of pair costs over all perfect matchings of the n items.

Input size limits: 0 <= n <= 18. cost has n rows and n columns.
The largest cases have n = 18 and must be solved in about one second.

Worked example:
n = 4
cost = [[0, 1, 4, 2],
        [1, 0, 3, 5],
        [4, 3, 0, 6],
        [2, 5, 6, 0]]
The optimal pairs are (0, 3) and (1, 2), with cost 2 + 3 = 5.
Return 5.
'''

ENTRY = "stable_pairing_conflict_min_cost"

def brute(n, cost):
    if n % 2 == 1:
        return -1
    if n == 0:
        return 0

    used = [False] * n
    best = None

    def rec(total):
        nonlocal best
        i = 0
        while i < n and used[i]:
            i += 1
        if i == n:
            if best is None or total < best:
                best = total
            return
        for j in range(i + 1, n):
            if used[j]:
                continue
            used[i] = True
            used[j] = True
            rec(total + cost[i][j])
            used[i] = False
            used[j] = False

    rec(0)
    return best

def gen_small(rng):
    tuples = [
        (0, []),
        (1, [[0]]),
        (2, [[0, 5], [5, 0]]),
        (3, [[0, 1, 2], [1, 0, 3], [2, 3, 0]]),
        (4, [[0, 1, 4, 2], [1, 0, 3, 5], [4, 3, 0, 6], [2, 5, 6, 0]]),
        (4, [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]),
        (6, [[0] * 6 for _ in range(6)]),
    ]
    for _ in range(20):
        n = rng.choice([0, 1, 2, 3, 4, 6, 8])
        cost = [[0] * n for _ in range(n)]
        for i in range(n):
            for j in range(i + 1, n):
                v = rng.randint(0, 10)
                cost[i][j] = v
                cost[j][i] = v
        tuples.append((n, cost))
    return tuples

def gen_large(rng):
    out = []
    for _ in range(3):
        n = 18
        cost = [[0] * n for _ in range(n)]
        for i in range(n):
            for j in range(i + 1, n):
                v = rng.randint(0, 99)
                cost[i][j] = v
                cost[j][i] = v
        out.append((n, cost))
    return out
