SPEC = '''
range_chmin_successor_query(a, updates, queries)

Maintain a static array a of length n under range chmin updates and answer queries.

Inputs:
- a: list of n integers, 0 <= n <= 200000.
- updates: list of m triples (l, r, v), 0 <= m <= 20000. Each update satisfies 0 <= l <= r < n. Applying it sets a[i] = min(a[i], v) for every i in [l, r]. Updates are applied in the given order, before any query is answered.
- queries: list of q integers, 0 <= q <= 20000. For each threshold t, find the smallest index i in [0, n-1] whose current value a[i] is at least t. If no such index exists, answer -1.

Return: list of q integers, one answer per query, in query order.

Rules: indices are 0-based; updates are not undone; queries see all updates; values are Python ints. The solution must handle the largest sizes in about a second.

Worked example:
a = [5, 1, 4, 4]
updates = [(0, 2, 3)]
queries = [1, 4, 5]
After the update, a = [3, 1, 3, 4]. For t = 1 the smallest index with value >= 1 is 0; for t = 4 it is 3; for t = 5 there is no index. Return [0, 3, -1].
'''

ENTRY = "range_chmin_successor_query"

def brute(a, updates, queries):
    arr = list(a)
    for l, r, v in updates:
        for i in range(l, r + 1):
            if v < arr[i]:
                arr[i] = v
    answers = []
    for t in queries:
        found = -1
        for i, x in enumerate(arr):
            if x >= t:
                found = i
                break
        answers.append(found)
    return answers

def gen_small(rng):
    return [
        ([], [], []),
        ([], [], [1]),
        ([7], [], [7]),
        ([7], [], [8]),
        ([7], [(0, 0, 3)], [4]),
        ([7], [(0, 0, 3)], [3]),
        ([2, 2, 2], [], [2]),
        ([2, 2, 2], [], [3]),
        ([5, 1, 4, 4], [(0, 2, 3)], [1, 4, 5]),
        ([5, 1, 4, 4], [(0, 3, 10)], [5]),
        ([5, 1, 4, 4], [(0, 3, 0)], [0]),
        ([5, 1, 4, 4], [(1, 2, 2)], [2]),
        ([9, 8, 7, 6], [(0, 3, 9)], [9]),
        ([9, 8, 7, 6], [(0, 3, 6)], [6]),
        ([3, 3, 3], [(0, 2, 2)], [3]),
        ([3, 3, 3], [(0, 2, 2)], [2]),
        ([1, 2, 3, 4], [(0, 1, 10), (2, 3, 0)], [1, 4]),
        ([1, 2, 3, 4], [(0, 3, 2)], [2]),
        ([1, 2, 3, 4], [(0, 3, 2)], [3]),
        ([10, 20, 30], [(1, 1, 25)], [25]),
        ([10, 20, 30], [(1, 1, 15)], [25]),
        ([10, 20, 30], [(0, 2, 20)], [20]),
        ([10, 20, 30], [(0, 2, 20)], [10]),
        ([-5, -1, 0], [], [-5]),
        ([-5, -1, 0], [], [1]),
        ([-5, -1, 0], [(0, 2, -10)], [-10]),
        ([-5, -1, 0], [(0, 2, -10)], [-6]),
        ([100, 1, 100], [(0, 2, 50)], [50]),
        ([100, 1, 100], [(0, 2, 50)], [2]),
        ([100, 1, 100], [(0, 2, 50)], [51]),
    ]

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 200000
        m = 20000
        q = 20000
        a = [rng.randint(0, 10 ** 9) for _ in range(n)]
        updates = []
        for _ in range(m):
            l = rng.randrange(n)
            r = rng.randrange(l, n)
            v = rng.randint(0, 10 ** 9)
            updates.append((l, r, v))
        queries = [rng.randint(0, 10 ** 9) for _ in range(q)]
        tuples.append((a, updates, queries))
    return tuples
