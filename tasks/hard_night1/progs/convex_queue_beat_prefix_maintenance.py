SPEC = '''
convex_queue_beat_prefix_maintenance(n, parent, l, r, w, updates, queries)

You are given a rooted tree with n nodes, indexed 0..n-1. `parent[0] == -1`, and for every i > 0, `0 <= parent[i] < i`. The tree is rooted at node 0.

Each node i has an integer interval `[l[i], r[i]]` with `0 <= l[i] <= r[i] <= 10^9`, and an integer weight `w[i]`.

First apply all updates in the given order. Each update is a pair `[i, delta]` and adds `delta` to `w[i]`. After all updates, define

    cost[i] = w[i] * (r[i] - l[i] + 1)

and define the prefix sum of node i as the sum of `cost[j]` over all nodes j on the root-to-i path, including i and the root:

    pref[i] = sum_{j on path from 0 to i} cost[j]

Then answer every query. `queries` is a list of integers k with `1 <= k <= n`. For each k, return the kth largest value among `pref[0], ..., pref[n-1]`, using 1-based rank. Ties are reported by value, not by node index.

Return a list `ans` of length `len(queries)`, where `ans[t]` is the answer to `queries[t]`.

Input size limits: `n`, `len(updates)`, and `len(queries)` are at most 8000. Weights and deltas are integers in `[-10^9, 10^9]`. Python integers are arbitrary precision. A correct solution must handle the largest inputs in about a second.

Worked example:

    n = 3
    parent = [-1, 0, 0]
    l = [0, 10, 20]
    r = [2, 12, 22]
    w = [1, 2, 4]
    updates = [[1, 1]]
    queries = [1, 2, 3]

After the update, `w = [1, 3, 4]`. The interval widths are all 3, so `cost = [3, 9, 12]`. The prefix sums are `pref[0] = 3`, `pref[1] = 3 + 9 = 12`, `pref[2] = 3 + 12 = 15`. The kth largest values are `15, 12, 3`, so the function returns `[15, 12, 3]`.
'''

ENTRY = "convex_queue_beat_prefix_maintenance"

def brute(n, parent, l, r, w, updates, queries):
    w = list(w)
    for i, delta in updates:
        w[i] += delta
    cost = [w[i] * (r[i] - l[i] + 1) for i in range(n)]
    pref = [0] * n
    for i in range(n):
        if parent[i] == -1:
            pref[i] = cost[i]
        else:
            pref[i] = pref[parent[i]] + cost[i]
    ans = []
    for k in queries:
        vals = sorted(pref, reverse=True)
        ans.append(vals[k - 1])
    return ans

def gen_small(rng):
    cases = [
        (0, [], [], [], [], [], []),
        (1, [-1], [5], [5], [7], [], [1]),
        (1, [-1], [0], [3], [2], [[0, 5]], [1]),
        (2, [-1, 0], [0, 0], [0, 0], [3, 0], [], [1, 2]),
        (2, [-1, 0], [0, 0], [0, 0], [3, 0], [[1, 4]], [1, 2]),
        (3, [-1, 0, 1], [0, 1, 2], [0, 1, 2], [1, 2, 3], [[2, 10]], [1, 2, 3]),
        (3, [-1, 0, 0], [0, 10, 20], [2, 12, 22], [1, 2, 4], [[1, 1]], [1, 2, 3]),
        (4, [-1, 0, 1, 1], [0, 0, 0, 0], [1, 1, 1, 1], [-5, 10, -3, 7], [[1, -20], [3, 100]], [1, 2, 3, 4]),
        (5, [-1, 0, 0, 1, 2], [0, 0, 0, 0, 0], [0, 0, 0, 0, 0], [0, 0, 0, 0, 0], [[2, 9], [4, -9]], [1, 2, 3, 4, 5]),
        (3, [-1, 0, 0], [0, 0, 0], [0, 0, 0], [10**9, -10**9, 0], [[0, -10**9], [1, 10**9]], [1, 2, 3]),
    ]
    for _ in range(30):
        n = rng.randint(1, 6)
        parent = [-1] + [rng.randrange(i) for i in range(1, n)]
        l = [rng.randint(0, 5) for _ in range(n)]
        r = [l[i] + rng.randint(0, 3) for i in range(n)]
        w = [rng.randint(-5, 5) for _ in range(n)]
        updates = [[rng.randrange(n), rng.randint(-5, 5)] for _ in range(rng.randint(0, 3))]
        queries = [rng.randint(1, n) for _ in range(rng.randint(1, 4))]
        cases.append((n, parent, l, r, w, updates, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 8000
        m = 8000
        q = 8000
        parent = [-1] + [rng.randrange(i) for i in range(1, n)]
        l = [rng.randint(0, 1000) for _ in range(n)]
        r = [l[i] + rng.randint(0, 2) for i in range(n)]
        w = [rng.randint(-100, 100) for _ in range(n)]
        updates = [[rng.randrange(n), rng.randint(-100, 100)] for _ in range(m)]
        queries = [1, n] + [rng.randint(1, n) for _ in range(q - 2)]
        cases.append((n, parent, l, r, w, updates, queries))
    return cases
