SPEC = '''
range_chmax_plus_prefix_sum_suffix_max_query

Function signature:
    range_chmax_plus_prefix_sum_suffix_max_query(a, updates, queries)

Input:
    a: list of n integers.
    updates: list of m triples (l, r, x), inclusive 0-based indices, 0 <= l <= r < n.
        Apply them in the given order. Each update sets, for every i in [l, r],
        a[i] = max(a[i], x).
    queries: list of q integers i, each a valid index 0 <= i < n. Queries may repeat.

After all updates are applied, for each query index i return:
    sum(a[0:i+1]) + max(a[i:n])

Return:
    A list of q integers, in the same order as queries.

Rules:
    - Indices are inclusive and 0-based.
    - Updates are applied sequentially; later updates see the results of earlier updates.
    - An update with x no greater than the current value at an index changes nothing there.
    - n, m, and q are at most 200000.
    - a[i] and x are integers in [-1000000000, 1000000000].
    - The solution must handle the largest sizes in about one second.

Worked example:
    a = [1, 5, 2, 4]
    updates = [(0, 2, 3)]
    queries = [0, 1, 2, 3]

    After the update, a = [3, 5, 3, 4].
    For i = 0: prefix sum = 3, suffix max = 5, answer = 8.
    For i = 1: prefix sum = 8, suffix max = 5, answer = 13.
    For i = 2: prefix sum = 11, suffix max = 4, answer = 15.
    For i = 3: prefix sum = 15, suffix max = 4, answer = 19.

    Return [8, 13, 15, 19].
'''

ENTRY = "range_chmax_plus_prefix_sum_suffix_max_query"


def brute(a, updates, queries):
    arr = list(a)
    for l, r, x in updates:
        for i in range(l, r + 1):
            if x > arr[i]:
                arr[i] = x
    out = []
    for i in queries:
        pref = sum(arr[: i + 1])
        suf = max(arr[i:])
        out.append(pref + suf)
    return out


def gen_small(rng):
    cases = [
        ([], [], []),
        ([7], [], [0]),
        ([7], [(0, 0, 10)], [0]),
        ([1, 5, 2, 4], [(0, 2, 3)], [0, 1, 2, 3]),
        ([5, 5, 5], [(0, 2, 1)], [0, 1, 2]),
        ([-3, -1, -2], [(0, 2, -10)], [0, 1, 2]),
        ([-3, -1, -2], [(0, 2, 5)], [0, 1, 2]),
        ([10, -10, 10], [(0, 2, 0)], [0, 1, 2]),
        ([2, 2, 2, 2], [(0, 1, 9), (2, 3, 9)], [0, 1, 2, 3]),
        ([4, 1, 4, 1], [(0, 3, 2)], [0, 1, 2, 3]),
        ([0], [(0, 0, -5)], [0]),
        ([0], [(0, 0, 5)], [0]),
        ([9, 8, 7, 6, 5], [(1, 3, 100)], [0, 1, 2, 3, 4]),
        ([9, 8, 7, 6, 5], [(1, 3, 100), (0, 4, 50)], [0, 1, 2, 3, 4]),
        ([3, 1, 2], [(0, 2, 2), (0, 2, 1)], [0, 1, 2]),
        ([3, 1, 2], [(0, 2, 1), (0, 2, 2)], [0, 1, 2]),
        ([1, 2, 3, 4, 5], [(0, 4, 10)], [0, 2, 4]),
        ([10, 9, 8, 7, 6], [(0, 4, 1)], [0, 2, 4]),
        ([-100, -50, -25, -10], [(0, 3, -1000)], [0, 1, 2, 3]),
        ([-100, -50, -25, -10], [(0, 3, 0)], [0, 1, 2, 3]),
        ([5, 4, 3, 2, 1], [(1, 3, 100)], [0, 1, 2, 3, 4]),
        ([1, 2, 3, 4, 5], [(0, 4, 3)], [0, 1, 2, 3, 4]),
        ([6, 6, 6, 6], [(0, 3, 6)], [0, 1, 2, 3]),
        ([6, 6, 6, 6], [(0, 3, 7)], [0, 1, 2, 3]),
        ([8, 1, 8, 1, 8], [(0, 4, 2)], [0, 1, 2, 3, 4]),
        ([-7, 3, -7, 3], [(0, 3, 0)], [0, 1, 2, 3]),
    ]
    for _ in range(8):
        n = rng.randint(1, 6)
        a = [rng.randint(-5, 5) for _ in range(n)]
        m = rng.randint(0, 4)
        updates = []
        for _ in range(m):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            x = rng.randint(-5, 5)
            updates.append((l, r, x))
        q = rng.randint(0, 5)
        queries = [rng.randint(0, n - 1) for _ in range(q)]
        cases.append((a, updates, queries))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        a = [rng.randint(-1000000000, 1000000000) for _ in range(n)]
        m = 200000
        updates = []
        for _ in range(m):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            x = rng.randint(-1000000000, 1000000000)
            updates.append((l, r, x))
        q = 200000
        queries = [rng.randint(0, n - 1) for _ in range(q)]
        cases.append((a, updates, queries))
    return cases
