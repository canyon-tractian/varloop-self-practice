SPEC = '''
range_chmin_add_rank_batch(n, a, queries)

Maintain an array of length n with initial values a. Process queries in order.
Each query is one of:
  ('chmin', l, r, v): for every index i in [l, r], replace a[i] by min(a[i], v).
  ('add', l, r, delta): for every index i in [l, r], add delta to a[i].
  ('rank', t): query the number of current elements strictly below t.

Return a list of integers containing the answer to each 'rank' query, in query order.

Limits: 0 <= n <= 100000, 0 <= len(queries) <= 100000.
All array values, deltas, thresholds, and v are integers in [-10^9, 10^9].
For range queries, 0 <= l <= r < n.
The solution must handle the largest sizes in about a second.

Worked example:
range_chmin_add_rank_batch(5, [5, 1, 4, 1, 3], [('chmin', 0, 2, 2), ('add', 1, 4, 10), ('rank', 5), ('rank', 20)])
returns [1, 5].
'''

ENTRY = "range_chmin_add_rank_batch"

def brute(n, a, queries):
    arr = list(a)
    out = []
    for q in queries:
        op = q[0]
        if op == 'chmin':
            _, l, r, v = q
            for i in range(l, r + 1):
                if arr[i] > v:
                    arr[i] = v
        elif op == 'add':
            _, l, r, delta = q
            for i in range(l, r + 1):
                arr[i] += delta
        elif op == 'rank':
            _, t = q
            out.append(sum(1 for x in arr if x < t))
        else:
            raise ValueError('unknown query')
    return out

def gen_small(rng):
    cases = [
        (0, [], [('rank', 0), ('rank', -1)]),
        (1, [5], [('rank', 5), ('rank', 6)]),
        (2, [3, 3], [('rank', 4), ('rank', 3)]),
        (3, [10, -5, 7], [('chmin', 0, 2, 0), ('rank', 0)]),
        (4, [1, 2, 3, 4], [('add', 0, 3, -10), ('rank', 0)]),
        (5, [5, 5, 5, 5, 5], [('chmin', 0, 4, 4), ('add', 0, 4, 1), ('rank', 5)]),
        (3, [7, 7, 7], [('add', 0, 2, 100), ('chmin', 0, 2, 50), ('rank', 60)]),
        (6, [-100, 0, 100, -100, 0, 100], [('rank', 0), ('rank', 101)]),
    ]
    for _ in range(30):
        n = rng.randint(0, 6)
        a = [rng.randint(-3, 6) for _ in range(n)]
        queries = []
        if n == 0:
            for _ in range(rng.randint(0, 2)):
                queries.append(('rank', rng.randint(-2, 2)))
        else:
            for _ in range(rng.randint(0, 6)):
                op = rng.choice(['chmin', 'add', 'rank'])
                if op == 'rank':
                    queries.append(('rank', rng.randint(-2, 8)))
                else:
                    l = rng.randint(0, n - 1)
                    r = rng.randint(l, n - 1)
                    queries.append((op, l, r, rng.randint(-3, 5)))
        cases.append((n, a, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 100000
        a = [rng.randint(-10**9, 10**9) for _ in range(n)]
        queries = []
        for _ in range(100000):
            op = rng.choice(['chmin', 'add', 'rank'])
            if op == 'rank':
                queries.append(('rank', rng.randint(-10**9, 10**9)))
            else:
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                queries.append((op, l, r, rng.randint(-10**6, 10**6)))
        cases.append((n, a, queries))
    return cases
