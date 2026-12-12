SPEC = '''
segment_tree_beats_range_chmin_range_increment(n, a, queries)

You are given an integer array a of length n and a list of queries. Process the queries in order and return a list of integers containing the answer to every max query, in query order.

Arguments:
- n: nonnegative integer, equal to len(a).
- a: list of n integers.
- queries: list of query lists. Each query is a list of four elements [op, l, r, x].
  - ['chmin', l, r, x]: for every index i with l <= i <= r, set a[i] = min(a[i], x).
  - ['inc', l, r, x]: for every index i with l <= i <= r, set a[i] = a[i] + x.
  - ['max', l, r, x]: append max(a[i] for i in [l, r]) to the output list. The value x for a max query is ignored and must be 0.

All bounds are 0-based and inclusive. l <= r always. Integer values may be negative.

Return value:
- A list of integers, one answer per max query, in the order the max queries appear.

Input size limits:
- 0 <= n <= 200000.
- 0 <= len(queries) <= 200000.
- -10^9 <= a[i] <= 10^9 and -10^9 <= x <= 10^9 for non-max queries.
- The solution must handle the largest sizes in about one second.

Worked example:
segment_tree_beats_range_chmin_range_increment(5, [3, 9, 2, 8, 5], [['chmin', 0, 4, 6], ['inc', 1, 3, 10], ['max', 0, 4, 0], ['chmin', 1, 3, 10], ['inc', 0, 4, -20], ['max', 0, 4, 0]])
returns [16, 10, -10].
'''

ENTRY = "segment_tree_beats_range_chmin_range_increment"

def brute(n, a, queries):
    arr = list(a)
    out = []
    for q in queries:
        op, l, r, x = q
        if op == 'chmin':
            for i in range(l, r + 1):
                if arr[i] > x:
                    arr[i] = x
        elif op == 'inc':
            for i in range(l, r + 1):
                arr[i] += x
        elif op == 'max':
            out.append(max(arr[l:r + 1]))
        else:
            raise ValueError('unknown query')
    return out

def gen_small(rng):
    cases = [
        (0, [], []),
        (1, [7], []),
        (1, [7], [['max', 0, 0, 0]]),
        (2, [5, 5], [['max', 0, 1, 0]]),
        (3, [1, 2, 3], [['max', 0, 2, 0]]),
        (3, [3, 2, 1], [['max', 0, 2, 0]]),
        (4, [10, -5, 10, -5], [['max', 0, 3, 0]]),
        (5, [3, 9, 2, 8, 5], [['chmin', 0, 4, 6], ['inc', 1, 3, 10], ['max', 0, 4, 0], ['chmin', 1, 3, 10], ['inc', 0, 4, -20], ['max', 0, 4, 0]]),
        (4, [1, 2, 3, 4], [['inc', 0, 3, 10], ['max', 0, 3, 0]]),
        (4, [1, 2, 3, 4], [['chmin', 0, 3, 2], ['max', 0, 3, 0]]),
        (4, [1, 2, 3, 4], [['chmin', 0, 3, 2], ['inc', 0, 3, 10], ['max', 0, 3, 0]]),
        (4, [-100, -100, -100, -100], [['inc', 0, 3, 1000], ['max', 0, 3, 0]]),
        (4, [100, -100, 100, -100], [['chmin', 0, 3, 0], ['max', 0, 3, 0]]),
        (5, [5, 4, 3, 2, 1], [['inc', 1, 3, 100], ['max', 0, 4, 0]]),
        (5, [5, 4, 3, 2, 1], [['chmin', 1, 3, 2], ['max', 0, 4, 0]]),
        (5, [5, 4, 3, 2, 1], [['inc', 1, 3, 100], ['chmin', 1, 3, 50], ['max', 0, 4, 0]]),
        (3, [0, 0, 0], [['inc', 0, 2, -5], ['max', 0, 2, 0]]),
        (3, [0, 0, 0], [['inc', 0, 2, -5], ['inc', 0, 2, -5], ['max', 0, 2, 0]]),
        (6, [1, 2, 3, 4, 5, 6], [['max', 2, 4, 0]]),
        (6, [1, 2, 3, 4, 5, 6], [['max', 0, 5, 0], ['max', 0, 2, 0], ['max', 3, 5, 0]]),
        (4, [7, 7, 7, 7], [['chmin', 0, 3, 8], ['max', 0, 3, 0]]),
        (4, [7, 7, 7, 7], [['chmin', 0, 3, 6], ['max', 0, 3, 0]]),
        (4, [7, 7, 7, 7], [['inc', 0, 3, -100], ['max', 0, 3, 0]]),
        (5, [9, 8, 7, 6, 5], [['inc', 0, 4, 1], ['chmin', 0, 4, 7], ['max', 0, 4, 0]]),
        (5, [9, 8, 7, 6, 5], [['chmin', 0, 4, 7], ['inc', 0, 4, 100], ['max', 0, 4, 0]]),
        (2, [-10, 10], [['inc', 0, 0, 20], ['max', 0, 1, 0]]),
        (2, [-10, 10], [['inc', 0, 0, 30], ['max', 0, 1, 0]]),
        (3, [1, 2, 3], [['max', 0, 0, 0], ['max', 1, 1, 0], ['max', 2, 2, 0]]),
        (4, [2, 4, 6, 8], [['inc', 0, 1, 100], ['max', 0, 3, 0]]),
        (4, [2, 4, 6, 8], [['chmin', 0, 1, 100], ['max', 0, 3, 0]]),
    ]
    return cases

def gen_large(rng):
    n = 200000
    a1 = list(range(n))
    q1 = []
    for i in range(200000):
        if i % 3 == 0:
            q1.append(['inc', 0, n - 1, 1])
        elif i % 3 == 1:
            q1.append(['chmin', 0, n - 1, 100000])
        else:
            q1.append(['max', 0, n - 1, 0])

    a2 = [10 ** 9] * n
    q2 = []
    for _ in range(200000):
        l = rng.randint(0, n - 1)
        r = rng.randint(l, n - 1)
        op = rng.choice(['inc', 'chmin', 'max'])
        x = 0 if op == 'max' else rng.randint(-10 ** 9, 10 ** 9)
        q2.append([op, l, r, x])

    a3 = list(range(n, 0, -1))
    q3 = []
    for _ in range(200000):
        l = rng.randint(0, n - 1)
        r = rng.randint(l, n - 1)
        op = rng.choice(['inc', 'chmin', 'max'])
        x = 0 if op == 'max' else rng.randint(-10 ** 9, 10 ** 9)
        q3.append([op, l, r, x])

    return [(n, a1, q1), (n, a2, q2), (n, a3, q3)]
