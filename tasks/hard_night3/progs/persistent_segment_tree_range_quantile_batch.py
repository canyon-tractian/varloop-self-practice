import random

SPEC = '''
persistent_segment_tree_range_quantile_batch(n, a, updates, queries)

You are given an array a of length n. Updates are applied in the order given.
Each update is a tuple (pos, value), where pos is 1-indexed and value is the
new value for a[pos]. Each query is a tuple (l, r, k, t), where 1 <= l <= r <= n,
1 <= k <= r - l + 1, and 0 <= t <= len(updates). The query asks: after applying
exactly the first t updates, find the kth smallest element in the subarray
a[l..r] (1-indexed). Return a list of integers, one answer per query, in the
same order as queries.

Constraints:
- 1 <= n <= 20000
- 0 <= len(updates) <= 20000
- 0 <= len(queries) <= 20000
- 0 <= a[i] <= 10**9
- 0 <= value in updates <= 10**9
- 1 <= l <= r <= n
- 1 <= k <= r - l + 1
- 0 <= t <= len(updates)

The solution must handle the largest sizes in about a second.

Worked example:
n = 5
a = [1, 2, 3, 4, 5]
updates = [(2, 10), (4, 0)]
queries = [(1, 5, 2, 0), (1, 5, 2, 1), (1, 5, 2, 2)]
returns [2, 3, 1]
'''

ENTRY = "persistent_segment_tree_range_quantile_batch"

def brute(n, a, updates, queries):
    answers = []
    for l, r, k, t in queries:
        cur = list(a)
        for i in range(t):
            pos, value = updates[i]
            cur[pos - 1] = value
        sub = cur[l - 1:r]
        sub.sort()
        answers.append(sub[k - 1])
    return answers

def gen_small(rng):
    return [
        (1, [7], [], [(1, 1, 1, 0)]),
        (1, [7], [], [(1, 1, 1, 0), (1, 1, 1, 0)]),
        (3, [5, 5, 5], [], [(1, 3, 2, 0), (1, 3, 3, 0)]),
        (3, [9, 1, 9], [(2, 9)], [(1, 3, 2, 1)]),
        (5, [1, 2, 3, 4, 5], [(2, 10), (4, 0)], [(1, 5, 2, 0), (1, 5, 2, 1), (1, 5, 2, 2)]),
        (4, [0, 0, 0, 0], [(1, 10**9)], [(1, 4, 4, 1), (1, 4, 1, 1)]),
        (4, [10**9, 10**9, 10**9, 10**9], [(2, 0)], [(1, 4, 1, 1), (1, 4, 4, 1)]),
        (2, [3, 4], [(1, 4), (2, 3)], [(1, 2, 1, 2), (1, 2, 2, 2)]),
        (5, [1, 2, 3, 4, 5], [(3, 100)], [(2, 4, 1, 1), (2, 4, 3, 1)]),
        (5, [1, 2, 3, 4, 5], [(3, 100)], [(2, 4, 2, 0), (2, 4, 2, 1)]),
        (6, [1, 2, 3, 4, 5, 6], [(1, 6), (6, 1)], [(1, 6, 3, 2)]),
        (4, [8, 8, 8, 8], [(1, 1), (2, 2), (3, 3), (4, 4)], [(1, 4, 2, 2), (1, 4, 3, 4)]),
        (3, [5, 6, 7], [(1, 7), (2, 7), (3, 7)], [(1, 3, 1, 3), (1, 3, 3, 3)]),
        (2, [1, 2], [(1, 2)], [(1, 2, 1, 1), (1, 2, 2, 1)]),
        (1, [10**9], [(1, 0)], [(1, 1, 1, 1)]),
        (1, [0], [(1, 10**9)], [(1, 1, 1, 1)]),
        (3, [1, 2, 3], [], []),
        (3, [1, 2, 3], [(1, 3)], []),
        (4, [5, 5, 5, 5], [(1, 1), (2, 2), (3, 3), (4, 4)], [(1, 4, 1, 0), (1, 4, 4, 0)]),
        (4, [5, 5, 5, 5], [(1, 1), (2, 2), (3, 3), (4, 4)], [(1, 4, 1, 4), (1, 4, 4, 4)]),
        (5, [2, 4, 6, 8, 10], [(2, 1), (4, 9)], [(1, 5, 3, 2)]),
        (5, [2, 4, 6, 8, 10], [(2, 1), (4, 9)], [(1, 5, 3, 1)]),
        (5, [2, 4, 6, 8, 10], [(2, 1), (4, 9)], [(1, 5, 3, 0)]),
        (6, [1, 1, 2, 2, 3, 3], [(3, 1), (4, 3)], [(1, 6, 3, 2), (1, 6, 4, 2)]),
        (6, [1, 1, 2, 2, 3, 3], [(3, 1), (4, 3)], [(1, 6, 2, 1), (1, 6, 5, 1)]),
    ]

def gen_large(rng):
    n = 20000
    m = 20000
    q = 20000
    a = [rng.randint(0, 10**9) for _ in range(n)]
    updates = [(rng.randint(1, n), rng.randint(0, 10**9)) for _ in range(m)]
    queries = []
    for _ in range(q):
        l = rng.randint(1, n)
        r = rng.randint(l, n)
        k = rng.randint(1, r - l + 1)
        t = rng.randint(0, m)
        queries.append((l, r, k, t))
    return [(n, a, updates, queries) for _ in range(3)]
