SPEC = '''
prefix_gcd_lazy_fenwick_query(a, ops)

You are given a list `a` of nonnegative integers. Each element `a[j]` is an exponent, so the corresponding number is `2 ** a[j]`.

`ops` is a list of operations applied in order. Each operation is one of:
- `('add', l, r, delta)`: add the nonnegative integer `delta` to every `a[j]` with `l <= j <= r`, where indices are 0-based and `l <= r`.
- `('query', i)`: append to the output the gcd of the numbers `2 ** a[0], 2 ** a[1], ..., 2 ** a[i]`.

Return a list containing the results of all `('query', i)` operations, in the order they appear.

Rules:
- `0 <= len(a) <= 150000`.
- `0 <= a[j] <= 60`.
- `0 <= delta <= 1000000000`.
- `0 <= i < len(a)` for every query.
- `len(ops) <= 150000`.
- The solution must handle the largest sizes in about a second.
- Return only plain Python integers in a list.

Worked example:
`a = [1, 3, 2]`
`ops = [('add', 0, 1, 1), ('query', 2), ('query', 0)]`
After the add operation, `a = [2, 4, 2]`.
The first query returns `gcd(2**2, 2**4, 2**2) = 4`.
The second query returns `gcd(2**2) = 4`.
Return `[4, 4]`.
'''

ENTRY = "prefix_gcd_lazy_fenwick_query"

def brute(a, ops):
    arr = list(a)
    out = []
    for op in ops:
        if op[0] == 'add':
            _, l, r, delta = op
            for i in range(l, r + 1):
                arr[i] += delta
        elif op[0] == 'query':
            _, i = op
            out.append(1 << min(arr[:i + 1]))
        else:
            raise ValueError("unknown operation")
    return out

def gen_small(rng):
    cases = [
        ([], []),
        ([0], [('query', 0)]),
        ([7], [('query', 0)]),
        ([2, 2, 2], [('query', 2)]),
        ([5, 0, 5], [('query', 1)]),
        ([1, 3, 2], [('query', 0), ('query', 1), ('query', 2)]),
        ([1, 3, 2], [('add', 0, 1, 1), ('query', 2), ('query', 0)]),
        ([10, 10], [('add', 0, 0, 5), ('query', 1)]),
        ([0, 5, 0], [('add', 0, 2, 3), ('query', 2)]),
        ([4, 1, 4], [('add', 1, 1, 2), ('query', 2)]),
        ([6, 6, 6, 6], [('add', 0, 3, 2), ('query', 3)]),
        ([2, 5, 2, 5], [('query', 3)]),
        ([0, 0, 0], [('add', 0, 2, 1), ('query', 2)]),
        ([3], [('add', 0, 0, 7), ('query', 0)]),
        ([8, 7, 6], [('add', 0, 2, 1), ('query', 0), ('query', 1), ('query', 2)]),
        ([1, 2, 3, 4], [('add', 1, 2, 10), ('query', 3)]),
        ([9, 8, 7, 6, 5], [('query', 4)]),
        ([5, 4, 3, 2, 1], [('add', 0, 4, 1), ('query', 4)]),
        ([2, 2, 1, 2], [('add', 2, 2, 5), ('query', 3)]),
        ([0, 1, 2, 3, 4], [('add', 0, 4, 10), ('query', 4)]),
        ([4, 4, 4], [('add', 0, 1, 3), ('query', 2)]),
        ([1, 1, 1, 1], [('add', 0, 3, 9), ('query', 0), ('query', 3)]),
        ([7, 3, 7], [('add', 1, 1, 4), ('query', 2)]),
        ([5, 5], [('add', 0, 1, 0), ('query', 1)]),
        ([2, 4, 6, 8], [('add', 0, 3, 2), ('query', 0), ('query', 3)]),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 6)
        a = [rng.randint(0, 5) for _ in range(n)]
        ops = []
        if n > 0:
            for _ in range(rng.randint(0, 8)):
                if rng.random() < 0.5:
                    l = rng.randint(0, n - 1)
                    r = rng.randint(l, n - 1)
                    ops.append(('add', l, r, rng.randint(0, 4)))
                else:
                    ops.append(('query', rng.randint(0, n - 1)))
        cases.append((a, ops))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 140000
        a = [rng.randint(0, 60) for _ in range(n)]
        ops = []
        for _ in range(140000):
            if rng.random() < 0.5:
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                ops.append(('add', l, r, rng.randint(0, 1000000000)))
            else:
                ops.append(('query', rng.randint(0, n - 1)))
        cases.append((a, ops))
    return cases
