SPEC = '''maximum_weight_noncrossing_convex_polygon_path(n, weights) -> int

Points p_i = (i, i*i) for i = 0, ..., n-1 are in convex position and are labeled left-to-right. weights is an n x n list of lists; only weights[i][j] for i < j is used, and it is the weight of the chord (p_i, p_j).

A matching is a set of disjoint pairs (i, j) with i < j. Two pairs (i, j) and (k, l), where i < j and k < l, cross iff i < k < j < l or k < i < l < j; otherwise they are noncrossing.

Return the maximum total weight of a noncrossing matching. The empty matching has weight 0. If n < 2, return 0. weights may be negative. n is at most 300, and weights are integers in [-10^9, 10^9]. The solution must handle n = 300 in about one second.

Worked example: n = 4 and
weights = [
    [0, 1, 5, 2],
    [0, 0, 3, 4],
    [0, 0, 0, 6],
    [0, 0, 0, 0],
]
returns 7, achieved by the noncrossing matching (0, 1) and (2, 3).'''

ENTRY = "maximum_weight_noncrossing_convex_polygon_path"

def brute(n, weights):
    if n < 2:
        return 0

    best = 0
    vertices = list(range(n))

    def rec(remaining, chosen, total):
        nonlocal best
        if not remaining:
            if total > best:
                best = total
            return

        i = remaining[0]
        rec(remaining[1:], chosen, total)

        for idx in range(1, len(remaining)):
            j = remaining[idx]
            ok = True
            for a, b in chosen:
                if (i < a < j < b) or (a < i < b < j):
                    ok = False
                    break
            if not ok:
                continue
            rest = remaining[1:idx] + remaining[idx + 1:]
            rec(rest, chosen + [(i, j)], total + weights[i][j])

    rec(vertices, [], 0)
    return best

def gen_small(rng):
    cases = [
        (0, []),
        (1, [[0]]),
        (2, [[0, 5], [0, 0]]),
        (3, [[0, 1, 2], [0, 0, 3], [0, 0, 0]]),
        (4, [[0, 1, 5, 2], [0, 0, 3, 4], [0, 0, 0, 6], [0, 0, 0, 0]]),
        (4, [[0, -1, -2, -3], [0, 0, -4, -5], [0, 0, 0, -6], [0, 0, 0, 0]]),
        (4, [[0, 1, 1, 1], [0, 0, 1, 1], [0, 0, 0, 1], [0, 0, 0, 0]]),
        (2, [[0, 10 ** 9], [0, 0]]),
        (4, [[0, 10 ** 9, -10 ** 9, 0], [0, 0, -10 ** 9, 10 ** 9], [0, 0, 0, -10 ** 9], [0, 0, 0, 0]]),
        (5, [[0, 1, 2, 3, 4], [0, 0, 5, 6, 7], [0, 0, 0, 8, 9], [0, 0, 0, 0, 10], [0, 0, 0, 0, 0]]),
        (6, [[0, 2, 1, 4, 3, 5], [0, 0, 6, 1, 2, 3], [0, 0, 0, 7, 8, 1], [0, 0, 0, 0, 9, 2], [0, 0, 0, 0, 0, 10], [0, 0, 0, 0, 0, 0]]),
        (7, [[0, 1, 2, 3, 4, 5, 6], [0, 0, 7, 8, 9, 10, 11], [0, 0, 0, 12, 13, 14, 15], [0, 0, 0, 0, 16, 17, 18], [0, 0, 0, 0, 0, 19, 20], [0, 0, 0, 0, 0, 0, 21], [0, 0, 0, 0, 0, 0, 0]]),
        (8, [[0, 3, 1, 4, 1, 5, 9, 2], [0, 0, 6, 5, 3, 5, 8, 9], [0, 0, 0, 7, 9, 3, 2, 3], [0, 0, 0, 0, 8, 4, 6, 2], [0, 0, 0, 0, 0, 6, 2, 6], [0, 0, 0, 0, 0, 0, 4, 3], [0, 0, 0, 0, 0, 0, 0, 3], [0, 0, 0, 0, 0, 0, 0, 0]]),
    ]

    while len(cases) < 30:
        n = rng.randint(0, 8)
        weights = [[0] * n for _ in range(n)]
        for i in range(n):
            for j in range(i + 1, n):
                weights[i][j] = rng.randint(-5, 10)
        cases.append((n, weights))

    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 300
        weights = [[0] * n for _ in range(n)]
        for i in range(n):
            for j in range(i + 1, n):
                weights[i][j] = rng.randint(-100, 100)
        cases.append((n, weights))
    return cases
