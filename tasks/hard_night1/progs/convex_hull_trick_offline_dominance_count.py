SPEC = '''
convex_hull_trick_offline_dominance_count(slopes, intercepts, queries)

You are given n lines L_i: y = slopes[i] * x + intercepts[i], for 0 <= i < n, and q query x-values queries[0..q-1].

A line i is on the lower hull at query x if its value y_i(x) = slopes[i]*x + intercepts[i] is minimal among all lines at x. Ties are allowed: every line attaining the minimal value is on the lower hull.

For an ordered pair i != j, line i dominates line j at query x if line i is on the lower hull at x and y_i(x) < y_j(x).

For an unordered pair {i, j} with i < j, let D(i, j) be the number of query indices t such that line i dominates line j at queries[t].

Return the number of unordered pairs {i, j}, i < j, for which D(i, j) == 1.

Rules:
- Labels are 0-based.
- Strict inequality y_i(x) < y_j(x) is required for domination.
- If i is not on the lower hull at x, i does not dominate any line at x, even if it is below some other line.
- If i and j have equal values at x, i does not dominate j.
- If n == 0 or q == 0, return 0.
- Input size limits: 0 <= n <= 1000, 0 <= q <= 1000. Slopes, intercepts, and query values are integers in [-10^9, 10^9].
- The solution must handle the largest sizes in about a second.

Worked example:
slopes = [0, 1, -1]
intercepts = [0, -10, -10]
queries = [-5, 5]

At x = -5: y = [0, -15, -5], so line 1 is on the lower hull and dominates line 2.
At x = 5: y = [0, -5, -15], so line 2 is on the lower hull; line 1 is not on the lower hull.

Only pair (1, 2) has D(1, 2) == 1, so the return value is 1.
'''

ENTRY = "convex_hull_trick_offline_dominance_count"

def brute(slopes, intercepts, queries):
    n = len(slopes)
    q = len(queries)
    ans = 0
    for i in range(n):
        for j in range(i + 1, n):
            d = 0
            for x in queries:
                yi = slopes[i] * x + intercepts[i]
                yj = slopes[j] * x + intercepts[j]
                i_on_hull = True
                for k in range(n):
                    yk = slopes[k] * x + intercepts[k]
                    if yk < yi:
                        i_on_hull = False
                        break
                if i_on_hull and yi < yj:
                    d += 1
            if d == 1:
                ans += 1
    return ans

def gen_small(rng):
    cases = [
        ([], [], []),
        ([], [], [1, 2]),
        ([0], [0], []),
        ([0], [0], [0]),
        ([0], [5], [0, 1, -1]),
        ([1, 2], [0, 0], []),
        ([0, 0], [5, 5], [3]),
        ([0, 0], [5, 4], [3]),
        ([0, 1], [0, -10], [-5, 5]),
        ([0, 1, -1], [0, -10, -10], [-5, 5]),
        ([2, 2, 2], [1, 2, 3], [0, 1]),
        ([-5, 5], [100, -100], [0, 10, -10]),
        ([1, 1, 1], [0, 0, 0], [0, 1, 2]),
        ([3, -2, 4], [-1, 7, 2], [-2, 0, 3]),
        ([0, 0, 0, 0], [1, 1, 1, 1], [0]),
        ([1, -1, 0], [0, 0, 5], [1, -1]),
        ([10, -10, 5], [-20, 30, -5], [-3, 0, 4]),
        ([-1, -1, -1], [5, 5, 5], [0]),
        ([5, -5], [0, 0], [0, 1, -1]),
        ([2, 2, 1], [0, 0, -1], [0, 1]),
        ([0, 2, -2], [3, -1, 4], [-1, 0, 1]),
        ([1, -1, 2], [2, -2, 0], [-2, 0, 2]),
        ([4, -4, 4], [0, 1, 0], [-1, 0, 1]),
        ([-2, 3, -1], [1, -1, 2], [-1, 1]),
        ([7, -7, 7, -7], [0, 0, 0, 0], [0, 1, -1]),
    ]
    for _ in range(12):
        n = rng.randint(0, 5)
        q = rng.randint(0, 4)
        slopes = [rng.randint(-3, 3) for _ in range(n)]
        intercepts = [rng.randint(-5, 5) for _ in range(n)]
        queries = [rng.randint(-3, 3) for _ in range(q)]
        cases.append((slopes, intercepts, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 1000
        q = 1000
        slopes = [rng.randint(-1000, 1000) for _ in range(n)]
        intercepts = [rng.randint(-1000, 1000) for _ in range(n)]
        queries = [rng.randint(-1000, 1000) for _ in range(q)]
        cases.append((slopes, intercepts, queries))
    return cases
