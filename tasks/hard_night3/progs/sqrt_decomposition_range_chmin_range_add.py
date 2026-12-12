import random

SPEC = '''
sqrt_decomposition_range_chmin_range_add(n, a, queries)

You are given an array a of length n and a sequence of queries.
Indices are inclusive and 0-based.

Operations:
- ('chmin', l, r, v): for every i in [l, r], set a[i] = min(a[i], v).
- ('add', l, r, v): for every i in [l, r], set a[i] = a[i] + v.
- ('sum', l, r): output the sum of a[i] for i in [l, r].

Return a list of integers: the outputs of all 'sum' queries, in the order they appear.

Input limits:
- 0 <= n <= 40000
- 0 <= len(queries) <= 40000
- a[i] are integers in [-10^9, 10^9]
- v is an integer in [-10^9, 10^9]
- l <= r always
- The solution must handle the largest sizes in about a second.

Worked example:
n = 5
a = [4, 8, 2, 9, 5]
queries = [
    ('chmin', 0, 2, 6),
    ('add', 1, 4, 10),
    ('sum', 0, 4),
    ('chmin', 0, 4, 7),
    ('sum', 0, 4),
]

After ('chmin', 0, 2, 6): [4, 6, 2, 9, 5]
After ('add', 1, 4, 10): [4, 16, 12, 19, 15]
First sum: 4 + 16 + 12 + 19 + 15 = 66
After ('chmin', 0, 4, 7): [4, 7, 7, 7, 7]
Second sum: 4 + 7 + 7 + 7 + 7 = 32

Return [66, 32].
'''

ENTRY = "sqrt_decomposition_range_chmin_range_add"

def brute(n, a, queries):
    arr = list(a)
    out = []
    for q in queries:
        typ = q[0]
        if typ == 'chmin':
            _, l, r, v = q
            for i in range(l, r + 1):
                if arr[i] > v:
                    arr[i] = v
        elif typ == 'add':
            _, l, r, v = q
            for i in range(l, r + 1):
                arr[i] += v
        elif typ == 'sum':
            _, l, r = q
            out.append(sum(arr[l:r + 1]))
        else:
            raise ValueError("unknown query")
    return out

def gen_small(rng):
    cases = [
        (0, [], []),
        (1, [123], [('sum', 0, 0)]),
        (3, [5, 5, 5], [('chmin', 0, 2, 3), ('sum', 0, 2)]),
        (4, [10, 20, 30, 40], [('chmin', 1, 2, 25), ('sum', 0, 3)]),
        (5, [7, 7, 7, 7, 7], [('add', 0, 4, 100), ('chmin', 0, 4, 50), ('sum', 0, 4)]),
        (6, [1, 2, 3, 4, 5, 6], [('add', 2, 4, 10), ('sum', 0, 5), ('chmin', 0, 5, 2), ('sum', 0, 5)]),
        (2, [0, 0], [('chmin', 0, 1, -5), ('sum', 0, 1)]),
        (3, [100, 200, 300], [('add', 0, 2, -1000), ('sum', 0, 2)]),
        (4, [9, 9, 9, 9], [('chmin', 0, 3, 8), ('add', 0, 3, 1000), ('sum', 0, 3)]),
        (5, [1, 2, 3, 4, 5], [('sum', 0, 4), ('chmin', 1, 3, 2), ('sum', 0, 4)]),
    ]
    for _ in range(16):
        n = rng.randint(0, 6)
        a = [rng.randint(-20, 20) for _ in range(n)]
        queries = []
        if n > 0:
            q = rng.randint(0, 8)
            for _ in range(q):
                typ = rng.choice(['chmin', 'add', 'sum'])
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                if typ == 'sum':
                    queries.append(('sum', l, r))
                else:
                    v = rng.randint(-30, 30)
                    queries.append((typ, l, r, v))
        cases.append((n, a, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 40000
        a = [rng.randint(0, 10 ** 9) for _ in range(n)]
        m = 40000
        queries = []
        for _ in range(m):
            typ = rng.choice(['chmin', 'add', 'sum'])
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            if typ == 'sum':
                queries.append(('sum', l, r))
            else:
                v = rng.randint(-10 ** 6, 10 ** 6)
                queries.append((typ, l, r, v))
        cases.append((n, a, queries))
    return cases
