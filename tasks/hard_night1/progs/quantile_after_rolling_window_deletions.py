SPEC = '''
quantile_after_rolling_window_deletions(stream, queries, window, k)

Given a stream of integers `stream` of length n, process the queries in the given nondecreasing order. At query time t (0-based), the active set is the last `window` inserted values ending at t: `stream[max(0, t - window + 1):t + 1]`. If fewer than `window` values have been inserted by time t, the active set is `stream[:t + 1]`.

Return a list of length len(queries). For each query t, return the kth smallest value in the active set, using 1-based rank k, or None if k is larger than the active-set size. Values are integers and may be negative. Queries are valid: 0 <= t < n, queries are nondecreasing, window >= 1, and k >= 1.

Input limits: n up to 200000, len(queries) up to 200000, window up to 200000, k up to 200000, and values are between -1000000000 and 1000000000 inclusive. The largest tested cases have n = len(queries) = 200000, window = 50000, and k in {1, 25000, 50000}; all three must finish in about a second.

Worked example:
quantile_after_rolling_window_deletions([5, 1, 4, 2, 3], [0, 2, 4], 3, 2)
returns [None, 4, 3]
because at t=0 the active set is [5] and k=2 is invalid; at t=2 the active set is [5, 1, 4], whose 2nd smallest value is 4; at t=4 the active set is [4, 2, 3], whose 2nd smallest value is 3.
'''

ENTRY = "quantile_after_rolling_window_deletions"

def brute(stream, queries, window, k):
    out = []
    for t in queries:
        if k < 1:
            out.append(None)
            continue
        start = t - window + 1
        if start < 0:
            start = 0
        active = stream[start:t + 1]
        if k > len(active):
            out.append(None)
        else:
            out.append(sorted(active)[k - 1])
    return out

def gen_small(rng):
    cases = [
        ([], [], 1, 1),
        ([7], [0], 1, 1),
        ([7], [0], 5, 1),
        ([7], [0], 1, 2),
        ([5, 1, 4, 2, 3], [0, 2, 4], 3, 2),
        ([1, 1, 1, 1], [0, 1, 2, 3], 2, 2),
        ([-5, -1, 0, 5], [0, 1, 2, 3], 2, 1),
        ([1000000000, -1000000000, 0], [0, 1, 2], 2, 2),
        ([3, 3, 3], [0, 1, 2], 1, 1),
        ([9, 8, 7, 6, 5], [4], 5, 3),
        ([9, 8, 7, 6, 5], [4], 2, 2),
        ([2, 2, 2, 2, 2], [0, 1, 2, 3, 4], 3, 3),
        ([4, 1, 4, 1, 4], [0, 1, 2, 3, 4], 3, 2),
        ([100, 200, 300], [0, 1, 2], 3, 1),
        ([100, 200, 300], [0, 1, 2], 2, 2),
        ([5, 5, 5, 5], [0, 1, 2, 3], 4, 4),
        ([1, 2, 3, 4, 5, 6], [0, 2, 5], 3, 2),
        ([1, 2, 3, 4, 5, 6], [0, 2, 5], 6, 3),
        ([10, 20, 30, 40, 50], [0, 1, 2, 3, 4], 2, 1),
        ([10, 20, 30, 40, 50], [0, 1, 2, 3, 4], 2, 2),
        ([7, 7, 8, 8, 9], [0, 1, 2, 3, 4], 3, 2),
        ([1, 1, 2, 2, 3, 3], [0, 1, 2, 3, 4, 5], 4, 3),
        ([-100, -50, 0, 50, 100], [0, 1, 2, 3, 4], 3, 2),
        ([42], [0], 1, 1),
        ([1, 2, 3], [0, 1, 2], 1, 1),
        ([1, 2, 3], [0, 1, 2], 2, 1),
    ]
    for _ in range(6):
        n = rng.randint(0, 7)
        stream = [rng.randint(-20, 20) for _ in range(n)]
        if n == 0:
            queries = []
        else:
            m = rng.randint(0, n)
            queries = sorted(rng.sample(range(n), m))
        window = rng.randint(1, 4)
        k = rng.randint(1, 3)
        cases.append((stream, queries, window, k))
    return cases

def gen_large(rng):
    n = 200000
    queries = list(range(n))
    return [
        ([rng.randint(-1000000000, 1000000000) for _ in range(n)], queries, 50000, 25000),
        ([rng.randint(-1000000000, 1000000000) for _ in range(n)], queries, 50000, 1),
        ([rng.randint(-1000000000, 1000000000) for _ in range(n)], queries, 50000, 50000),
    ]
