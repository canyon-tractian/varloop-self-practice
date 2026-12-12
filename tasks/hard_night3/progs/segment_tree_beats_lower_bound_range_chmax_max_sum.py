SPEC = '''segment_tree_beats_lower_bound_range_chmax_max_sum(n, a, queries) -> list of int

You are given an array a of length n (0-based) and a list of queries. Process the queries in order and return the answers to the query operations, in the same order.

Query operations:
- ('chmax', l, r, v): for every index i with l <= i <= r, set a[i] = max(a[i], v).
- ('add', l, r, v): for every index i with l <= i <= r, set a[i] = a[i] + v.
- ('max', l, r): append max(a[l:r+1]) to the answer list.
- ('sum', l, r): append sum(a[l:r+1]) to the answer list.

Indices are 0-based and inclusive. n may be 0. Values are integers. The function must return a list of integers only.

Limits: 0 <= n <= 100000, 0 <= len(queries) <= 100000, and all array/query values are between -10**9 and 10**9. A correct solution must handle the largest sizes in about one second.

Worked example:
segment_tree_beats_lower_bound_range_chmax_max_sum(5, [1, 2, 3, 4, 5], [('chmax', 1, 3, 10), ('max', 0, 4), ('sum', 0, 4), ('add', 0, 2, 1), ('max', 0, 4)])
returns [10, 36, 11].
'''

ENTRY = "segment_tree_beats_lower_bound_range_chmax_max_sum"

def brute(n, a, queries):
    arr = list(a)
    ans = []
    for q in queries:
        op = q[0]
        if op == 'chmax':
            _, l, r, v = q
            for i in range(l, r + 1):
                if arr[i] < v:
                    arr[i] = v
        elif op == 'add':
            _, l, r, v = q
            for i in range(l, r + 1):
                arr[i] += v
        elif op == 'max':
            _, l, r = q
            ans.append(max(arr[l:r + 1]))
        elif op == 'sum':
            _, l, r = q
            ans.append(sum(arr[l:r + 1]))
    return ans

def gen_small(rng):
    cases = []
    cases.append((0, [], []))
    cases.append((1, [5], [('max', 0, 0), ('sum', 0, 0)]))
    cases.append((3, [5, 5, 5], [('max', 0, 2), ('sum', 0, 2)]))
    cases.append((4, [-10**9, 10**9, 0, -5], [('max', 0, 3), ('sum', 0, 3)]))
    cases.append((5, [1, 2, 3, 4, 5], [('chmax', 1, 3, 10), ('max', 0, 4), ('sum', 0, 4), ('add', 0, 2, 1), ('max', 0, 4)]))
    for _ in range(20):
        n = rng.randint(1, 6)
        a = [rng.randint(-20, 20) for _ in range(n)]
        queries = []
        for _ in range(rng.randint(1, 8)):
            op = rng.choice(['chmax', 'add', 'max', 'sum'])
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            if op in ('chmax', 'add'):
                queries.append((op, l, r, rng.randint(-20, 20)))
            else:
                queries.append((op, l, r))
        cases.append((n, a, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 100000
        a = [rng.randint(-10**9, 10**9) for _ in range(n)]
        queries = []
        for _ in range(100000):
            op = rng.choice(['chmax', 'add', 'max', 'sum'])
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            if op in ('chmax', 'add'):
                queries.append((op, l, r, rng.randint(-10**9, 10**9)))
            else:
                queries.append((op, l, r))
        cases.append((n, a, queries))
    return cases
