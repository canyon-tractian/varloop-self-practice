SPEC = '''
convex_hull_trick_dp_convex_segmentation(a, k)

Given a list `a` of `n` integers and an integer `k`, partition the sequence `a` into exactly `k` nonempty contiguous segments. For a segment from index `p` to index `i` (0-based, `p < i`), let `sum(p, i)` be the sum of `a[p:i]`. The cost of that segment is `sum(p, i) ** 2`. The total cost is the sum of the segment costs.

Return the minimum possible total cost as a Python integer.

Rules:
- `a` is a list of `n` integers.
- `k` is an integer with `0 <= k <= n`.
- If `n == 0`, then `k == 0` and the answer is `0`.
- If `n > 0`, then `1 <= k <= n`.
- Segments must be nonempty and cover the whole sequence exactly once, in order.
- Input size limits: `n` up to `6000`, `k` up to `n`, and `a[i]` are integers with absolute value at most `100`.
- A correct solution must handle the largest inputs in about one second.

Worked example:
- `a = [1, 2, 3]`, `k = 2`
- Best partition: `[1, 2]` and `[3]`, with segment sums `3` and `3`.
- Cost: `3**2 + 3**2 = 18`.
- Return `18`.
'''

ENTRY = "convex_hull_trick_dp_convex_segmentation"

def brute(a, k):
    n = len(a)
    if n == 0:
        return 0 if k == 0 else None
    if k < 1 or k > n:
        return None

    prefix = [0]
    for x in a:
        prefix.append(prefix[-1] + x)

    INF = float("inf")
    dp = [[INF for _ in range(k + 1)] for _ in range(n + 1)]
    dp[0][0] = 0

    for i in range(1, n + 1):
        for j in range(1, min(k, i) + 1):
            best = INF
            for p in range(0, i):
                if dp[p][j - 1] == INF:
                    continue
                s = prefix[i] - prefix[p]
                val = dp[p][j - 1] + s * s
                if val < best:
                    best = val
            dp[i][j] = best

    return dp[n][k]

def gen_small(rng):
    cases = [
        ([], 0),
        ([7], 1),
        ([0], 1),
        ([1, 2, 3], 1),
        ([1, 2, 3], 2),
        ([1, 2, 3], 3),
        ([-1, 2, -3], 2),
        ([10, -10, 10], 2),
        ([1, 1, 1, 1], 2),
        ([1, 1, 1, 1], 4),
        ([5, -5, 5, -5], 2),
        ([100, -1, 1, -1], 2),
        ([2, 4, 6, 8], 3),
        ([9, 8, 7, 6, 5], 2),
        ([3, 3, 3], 2),
        ([0, 0, 0, 0], 2),
        ([-5, -5, 10], 2),
        ([1, -2, 3, -4, 5], 3),
    ]
    for _ in range(20):
        n = rng.randint(0, 6)
        a = [rng.randint(-5, 5) for _ in range(n)]
        if n == 0:
            k = 0
        else:
            k = rng.randint(1, n)
        cases.append((a, k))
    return cases

def gen_large(rng):
    cases = []
    for n, k in [(6000, 250), (5000, 200), (4000, 300)]:
        a = [rng.randint(-50, 50) for _ in range(n)]
        cases.append((a, k))
    return cases
