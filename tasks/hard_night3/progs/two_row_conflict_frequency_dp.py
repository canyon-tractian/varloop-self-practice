SPEC = '''
two_row_conflict_frequency_dp(n, edges, limit)

Count the number of assignments of n labeled jobs (0 through n-1) to two rows (0 and 1) such that, for each row r, the number of edges in edges whose both endpoints are assigned to r is at most limit. Return the count modulo 1000000007.

Rules:
- edges is a list of unordered pairs (i, j) with 0 <= i < j < n.
- limit is a nonnegative integer.
- Row assignment is determined by each job independently; jobs are not interchangeable.
- An edge contributes 1 to the conflict frequency of a row exactly when both endpoints of the edge are in that row.
- The answer is the number of valid assignments modulo 1000000007.

Input size limits:
- 0 <= n <= 30
- 0 <= limit <= 2
- edges are distinct unordered pairs with 0 <= i < j < n
- at most 60 edges
- The solution must handle the largest sizes in about a second.

Worked example:
two_row_conflict_frequency_dp(2, [(0, 1)], 0) == 2
The two valid assignments are job 0 in row 0 and job 1 in row 1, or job 0 in row 1 and job 1 in row 0.
'''

ENTRY = "two_row_conflict_frequency_dp"

def brute(n, edges, limit):
    MOD = 1000000007
    edge_list = [tuple(e) for e in edges]
    total = 0
    for mask in range(1 << n):
        counts = [0, 0]
        ok = True
        for i, j in edge_list:
            ri = (mask >> i) & 1
            rj = (mask >> j) & 1
            if ri == rj:
                counts[ri] += 1
                if counts[ri] > limit:
                    ok = False
                    break
        if ok:
            total += 1
    return total % MOD

def gen_small(rng):
    tuples = [
        (0, [], 0),
        (0, [], 2),
        (1, [], 0),
        (1, [], 2),
        (2, [], 0),
        (2, [], 2),
        (2, [(0, 1)], 0),
        (2, [(0, 1)], 1),
        (2, [(0, 1)], 2),
        (3, [], 0),
        (3, [(0, 1)], 0),
        (3, [(0, 1)], 1),
        (3, [(0, 1), (1, 2)], 0),
        (3, [(0, 1), (1, 2)], 1),
        (3, [(0, 1), (0, 2), (1, 2)], 0),
        (3, [(0, 1), (0, 2), (1, 2)], 1),
        (3, [(0, 1), (0, 2), (1, 2)], 2),
        (4, [(0, 1), (2, 3)], 0),
        (4, [(0, 1), (2, 3)], 1),
        (4, [(0, 1), (1, 2), (2, 3), (0, 2)], 1),
        (4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)], 2),
        (5, [(0, 1), (1, 2), (2, 3), (3, 4), (0, 4)], 1),
        (5, [(0, 1), (1, 2), (2, 3), (3, 4), (0, 4)], 2),
        (6, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0)], 2),
        (6, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0), (0, 2), (1, 3)], 2),
    ]
    for _ in range(12):
        n = rng.randint(0, 5)
        limit = rng.randint(0, 2)
        pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
        k = rng.randint(0, min(len(pairs), 4))
        edges = list(rng.sample(pairs, k))
        tuples.append((n, edges, limit))
    return tuples

def gen_large(rng):
    out = []
    for _ in range(3):
        n = 30
        limit = 2
        pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
        k = rng.randint(35, 60)
        edges = list(rng.sample(pairs, k))
        out.append((n, edges, limit))
    return out
