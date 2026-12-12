import random

SPEC = '''
segment_tree_beats_range_chmin_count_below(a, updates, queries)

Given an integer array a of length n, apply a sequence of range updates in order,
then answer point queries.

Updates are tuples:
- ('chmin', l, r, x): for every index i with l <= i <= r, set a[i] = min(a[i], x) + 1.
- ('add', l, r, v): for every index i with l <= i <= r, set a[i] = a[i] + v.

Queries are tuples:
- ('count_below', x): ask how many current elements are <= x.

Return a list of integers, one answer per query, in query order.

All indices are inclusive. Operations are applied exactly in the order given.
Input size limits: n, len(updates), and len(queries) are each at most 100000.
Array values, x, and v are integers in [-10^9, 10^9].
The solution must handle the largest sizes in about one second.

Worked example:
a = [5, 3, 8, 1]
updates = [('chmin', 0, 2, 4), ('add', 1, 3, 2)]
queries = [('count_below', 5), ('count_below', 6)]

After ('chmin', 0, 2, 4): a = [5, 4, 5, 1]
After ('add', 1, 3, 2):      a = [5, 6, 7, 3]
count_below(5) = 2  # elements 5 and 3
count_below(6) = 3  # elements 5, 6, and 3
Return [2, 3].
'''

ENTRY = "segment_tree_beats_range_chmin_count_below"

def brute(a, updates, queries):
    arr = list(a)
    for op in updates:
        kind = op[0]
        if kind == 'chmin':
            _, l, r, x = op
            for i in range(l, r + 1):
                arr[i] = min(arr[i], x) + 1
        elif kind == 'add':
            _, l, r, v = op
            for i in range(l, r + 1):
                arr[i] += v
        else:
            raise ValueError(f"unknown update {kind!r}")
    answers = []
    for query in queries:
        kind = query[0]
        if kind == 'count_below':
            _, x = query
            answers.append(sum(1 for value in arr if value <= x))
        else:
            raise ValueError(f"unknown query {kind!r}")
    return answers

def gen_small(rng):
    cases = [
        ([], [], [('count_below', 0)]),
        ([7], [], [('count_below', 7), ('count_below', 6)]),
        ([5, 5, 5], [('add', 0, 2, 1)], [('count_below', 6), ('count_below', 5)]),
        ([10**9, -10**9, 0], [('chmin', 0, 2, -10**9), ('add', 0, 2, 10**9)], [('count_below', 10**9)]),
        ([3, 3, 4], [('chmin', 0, 2, 2)], [('count_below', 3), ('count_below', 2)]),
        ([1, 2, 3, 4], [('chmin', 1, 2, 10), ('add', 0, 3, -1)], [('count_below', 4)]),
        ([9, 8, 7, 6, 5], [('add', 0, 4, 100), ('chmin', 0, 4, 50)], [('count_below', 51), ('count_below', 100)]),
        ([0], [('chmin', 0, 0, 0), ('add', 0, 0, 0)], [('count_below', 1)]),
    ]
    for _ in range(24):
        n = rng.randint(0, 6)
        a = [rng.randint(-5, 5) for _ in range(n)]
        updates = []
        if n > 0:
            for _ in range(rng.randint(0, 4)):
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                if rng.random() < 0.5:
                    updates.append(('chmin', l, r, rng.randint(-5, 5)))
                else:
                    updates.append(('add', l, r, rng.randint(-3, 3)))
        queries = [('count_below', rng.randint(-6, 6)) for _ in range(rng.randint(0, 3))]
        cases.append((a, updates, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 100000
        a = [rng.randint(-10**9, 10**9) for _ in range(n)]
        updates = []
        for _ in range(100000):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            if rng.random() < 0.5:
                updates.append(('chmin', l, r, rng.randint(-10**9, 10**9)))
            else:
                updates.append(('add', l, r, rng.randint(-10**6, 10**6)))
        queries = [('count_below', rng.randint(-10**9, 10**9)) for _ in range(100000)]
        cases.append((a, updates, queries))
    return cases
