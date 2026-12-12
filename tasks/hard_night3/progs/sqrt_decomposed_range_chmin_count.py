import random

SPEC = '''
sqrt_decomposed_range_chmin_count(a, queries)

Given an array a of n integers and a list queries of operations, apply all operations in order and return the answers to count_eq and sum_range queries, in query order.

Operations are tuples:
- ('chmin', l, r, v): for every index i with l <= i <= r, set a[i] = min(a[i], v).
- ('count_eq', l, r, v): append the number of indices i in [l, r] whose current value equals v.
- ('sum_range', l, r): append the sum of current values a[i] for i in [l, r].

Rules:
- 0 <= n <= 100000, 0 <= m <= 100000 where m = len(queries).
- 0 <= a[i] <= 10^9, 0 <= v <= 10^9.
- For every range query, 0 <= l <= r < n.
- Return a list of integers: one answer per count_eq/sum_range query, in the order those queries appear.
- The solution must handle the largest sizes in about one second.

Worked example:
a = [5, 1, 4, 2]
queries = [('chmin', 0, 3, 3), ('count_eq', 0, 3, 3), ('sum_range', 0, 3)]
After chmin, a = [3, 1, 3, 2]. count_eq(0, 3, 3) = 2 and sum_range(0, 3) = 9.
Return [2, 9].
'''

ENTRY = "sqrt_decomposed_range_chmin_count"

def brute(a, queries):
    arr = list(a)
    ans = []
    for op in queries:
        kind = op[0]
        if kind == 'chmin':
            _, l, r, v = op
            for i in range(l, r + 1):
                if arr[i] > v:
                    arr[i] = v
        elif kind == 'count_eq':
            _, l, r, v = op
            ans.append(sum(1 for i in range(l, r + 1) if arr[i] == v))
        elif kind == 'sum_range':
            _, l, r = op
            ans.append(sum(arr[l:r + 1]))
        else:
            raise ValueError(f"unknown operation: {kind}")
    return ans

def gen_small(rng):
    out = [
        ([], []),
        ([0], [('sum_range', 0, 0)]),
        ([10 ** 9], [('chmin', 0, 0, 0), ('sum_range', 0, 0)]),
        ([7, 7, 7], [('count_eq', 0, 2, 7)]),
        ([5, 1, 4, 2], [('chmin', 0, 3, 3), ('count_eq', 0, 3, 3), ('sum_range', 0, 3)]),
        ([2, 2, 2], [('chmin', 0, 2, 5), ('count_eq', 0, 2, 2), ('sum_range', 0, 2)]),
        ([9, 8, 7, 6], [('chmin', 1, 2, 10), ('sum_range', 0, 3)]),
        ([1, 2, 3, 4], [('chmin', 0, 3, 2), ('count_eq', 0, 3, 2), ('sum_range', 0, 2)]),
        ([5, 5, 5, 5], [('chmin', 0, 3, 4), ('count_eq', 0, 3, 4), ('sum_range', 0, 3)]),
        ([3, 1, 2], [('chmin', 0, 2, 2), ('count_eq', 0, 2, 2), ('sum_range', 0, 2)]),
        ([4, 4, 4], [('chmin', 0, 1, 4), ('count_eq', 0, 2, 4)]),
        ([1, 2, 3], [('count_eq', 0, 2, 9), ('sum_range', 0, 2)]),
    ]
    for _ in range(15):
        n = rng.randint(0, 7)
        a = [rng.randint(0, 5) for _ in range(n)]
        queries = []
        if n:
            for _ in range(rng.randint(0, 6)):
                op = rng.choice(['chmin', 'count_eq', 'sum_range'])
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                if op == 'chmin':
                    queries.append(('chmin', l, r, rng.randint(0, 5)))
                elif op == 'count_eq':
                    queries.append(('count_eq', l, r, rng.randint(0, 5)))
                else:
                    queries.append(('sum_range', l, r))
        out.append((a, queries))
    return out

def gen_large(rng):
    out = []
    for _ in range(3):
        n = 100000
        a = [rng.randint(0, 1000) for _ in range(n)]
        queries = []
        for _ in range(100000):
            op = rng.choice(['chmin', 'count_eq', 'sum_range'])
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            if op == 'chmin':
                queries.append(('chmin', l, r, rng.randint(0, 1000)))
            elif op == 'count_eq':
                queries.append(('count_eq', l, r, rng.randint(0, 1000)))
            else:
                queries.append(('sum_range', l, r))
        out.append((a, queries))
    return out
