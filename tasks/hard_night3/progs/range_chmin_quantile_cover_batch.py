SPEC = '''
range_chmin_quantile_cover_batch(n, a, updates, queries)

You are given an array a of length n. The updates are applied in the order given.
Each update is a triple (l, r, v), inclusive 0-based indices, meaning:
    for i in range(l, r + 1):
        a[i] = min(a[i], v)

After all updates have been applied, each query is a triple (l, r, x), inclusive
0-based indices, meaning:
    return the number of indices i in range(l, r + 1) such that a[i] <= x

Return a list of integers, one answer per query, in query order.

Rules:
- 0 <= n <= 100000.
- len(a) == n.
- len(updates) <= 30000 and len(queries) <= 30000.
- Every update and query has 0 <= l <= r < n.
- Values are integers.
- Queries are answered after all updates, not online.
- The solution must handle the largest allowed sizes in about a second.

Worked example:
    n = 5
    a = [10, 20, 30, 40, 50]
    updates = [(1, 3, 25)]
    queries = [(0, 4, 25), (1, 3, 20)]

    After the update, a = [10, 20, 25, 25, 50].
    Query (0, 4, 25) counts four elements <= 25.
    Query (1, 3, 20) counts one element <= 20 in a[1:4] = [20, 25, 25].

    Return [4, 1].
'''

ENTRY = "range_chmin_quantile_cover_batch"

def brute(n, a, updates, queries):
    arr = list(a)
    for l, r, v in updates:
        for i in range(l, r + 1):
            if arr[i] > v:
                arr[i] = v
    answers = []
    for l, r, x in queries:
        count = 0
        for i in range(l, r + 1):
            if arr[i] <= x:
                count += 1
        answers.append(count)
    return answers

def gen_small(rng):
    return [
        (0, [], [], []),
        (1, [5], [], [(0, 0, 5)]),
        (1, [5], [(0, 0, 3)], [(0, 0, 4)]),
        (3, [5, 5, 5], [(0, 2, 7)], [(0, 2, 5)]),
        (3, [5, 1, 9], [(0, 2, 2)], [(0, 2, 2)]),
        (3, [5, 1, 9], [(0, 2, 2)], [(0, 2, 1)]),
        (5, [10, 20, 30, 40, 50], [(1, 3, 25)], [(0, 4, 25)]),
        (4, [7, 7, 7, 7], [(0, 3, 8)], [(0, 3, 7)]),
        (2, [-1000000000, 1000000000], [(0, 1, 0)], [(0, 1, 0)]),
        (2, [5, 6], [], [(0, 1, 4)]),
        (2, [5, 6], [], [(0, 1, 100)]),
        (3, [1, 2, 3], [(0, 2, 100)], [(0, 2, 3)]),
        (3, [5, 6, 7], [(0, 2, -100)], [(0, 2, -100)]),
        (5, [1, 2, 3, 4, 5], [(1, 3, 10)], [(0, 4, 10)]),
        (5, [1, 2, 3, 4, 5], [(1, 3, 2)], [(0, 4, 2)]),
        (5, [1, 2, 3, 4, 5], [(0, 4, 2)], [(1, 3, 2)]),
        (3, [1, 2, 3], [], []),
        (3, [1, 2, 3], [], [(0, 2, 2)]),
        (1, [9], [], [(0, 0, 9)]),
        (1, [9], [], [(0, 0, 8)]),
        (2, [5, 5], [(0, 0, 1)], [(0, 1, 5)]),
        (2, [5, 5], [(0, 0, 1)], [(0, 1, 1)]),
        (4, [4, 3, 2, 1], [(0, 3, 2)], [(0, 3, 2)]),
        (4, [4, 3, 2, 1], [(0, 3, 2)], [(0, 3, 1)]),
        (6, [1, 2, 3, 4, 5, 6], [(2, 4, 3)], [(0, 5, 3)]),
    ]

def gen_large(rng):
    n = 100000
    a = [rng.randint(0, 1000) for _ in range(n)]
    updates = []
    for _ in range(30000):
        l = rng.randint(0, n - 1)
        r = rng.randint(l, n - 1)
        v = rng.randint(0, 1000)
        updates.append((l, r, v))
    queries = []
    for _ in range(30000):
        l = rng.randint(0, n - 1)
        r = rng.randint(l, n - 1)
        x = rng.randint(0, 1000)
        queries.append((l, r, x))
    return [(n, a, updates, queries)] * 3
