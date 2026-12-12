```python
SPEC = '''
range_chmin_delta_query_fenwick(a, ops)

Maintain an integer array `a` of length `n` under a sequence of operations and answer point/sum queries.

Indices are 0-based and inclusive. `a` is a list of `n` integers. `ops` is a list of operation tuples.

Operations:
- `('chmin', l, r, v)`: for every index `i` with `l <= i <= r`, set `a[i] = min(a[i], v)`.
- `('delta', i, d)`: set `a[i] = min(a[i], d)`.
- `('point', i)`: append the current value `a[i]` to the answer list.
- `('sum', l, r)`: append the sum of `a[l], a[l+1], ..., a[r]` to the answer list.

Return a list of integers containing the answers to `('point', i)` and `('sum', l, r)` operations, in the order they appear in `ops`.

Rules:
- All indices are valid.
- `0 <= n <= 100000` and `0 <= len(ops) <= 100000`.
- Integer values, `v`, and `d` are in `[-1000000000, 1000000000]`.
- Empty arrays and empty operation lists are allowed.
- The solution must handle the largest sizes in about a second.

Worked example:
`a = [5, 1, 4, 3]`
`ops = [('chmin', 0, 2, 2), ('delta', 3, 2), ('sum', 0, 3), ('point', 1), ('chmin', 1, 3, 1), ('sum', 0, 3)]`
returns `[7, 1, 5]`.
'''

ENTRY = "range_chmin_delta_query_fenwick"

def brute(a, ops):
    arr = list(a)
    out = []
    for op in ops:
        kind = op[0]
        if kind == 'chmin':
            _, l, r, v = op
            for i in range(l, r + 1):
                if arr[i] > v:
                    arr[i] = v
        elif kind == 'delta':
            _, i, d = op
            if arr[i] > d:
                arr[i] = d
        elif kind == 'point':
            _, i = op
            out.append(arr[i])
        elif kind == 'sum':
            _, l, r = op
            out.append(sum(arr[l:r + 1]))
        else:
            raise ValueError('unknown operation')
    return out

def gen_small(rng):
    edge = [
        ([], []),
        ([7], []),
        ([5, 1, 4, 3], [('chmin', 0, 2, 2), ('delta', 3, 2), ('sum', 0, 3), ('point', 1), ('chmin', 1, 3, 1), ('sum', 0, 3)]),
        ([3, 3, 3], [('chmin', 0, 2, 2), ('sum', 0, 2)]),
        ([10, -5, 0, 7], [('delta', 1, -10), ('point', 1), ('sum', 0, 3)]),
        ([-100, -100, -100], [('chmin', 0, 2, -50), ('sum', 0, 2)]),
        ([0], [('delta', 0, 0), ('point', 0)]),
        ([2, 2, 2, 2], [('chmin', 0, 3, 1), ('sum', 0, 3), ('point', 2)]),
        ([1, 2, 3, 4, 5], [('sum', 1, 3), ('point', 4)]),
        ([5, 4, 3, 2, 1], [('chmin', 0, 4, 3), ('sum', 0, 4)]),
        ([9, 9, 9], [('delta', 0, 8), ('delta', 1, 8), ('delta', 2, 8), ('sum', 0, 2)]),
        ([1, 1, 1, 1, 1], [('chmin', 0, 4, 0), ('sum', 0, 4)]),
    ]
    cases = list(edge)
    for _ in range(20):
        n = rng.randint(1, 6)
        a = [rng.randint(-20, 20) for _ in range(n)]
        m = rng.randint(0, 10)
        ops = []
        for _ in range(m):
            kind = rng.choice(['chmin', 'delta', 'point', 'sum'])
            if kind == 'chmin':
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                v = rng.randint(-20, 20)
                ops.append(('chmin', l, r, v))
            elif kind == 'delta':
                i = rng.randint(0, n - 1)
                d = rng.randint(-20, 20)
                ops.append(('delta', i, d))
            elif kind == 'point':
                i = rng.randint(0, n - 1)
                ops.append(('point', i))
            else:
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                ops.append(('sum', l, r))
        cases.append((a, ops))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 100000
        m = 100000
        a = [rng.randint(-1000000000, 1000000000) for _ in range(n)]
        ops = []
        for j in range(m):
            kind = ('chmin', 'delta', 'point', 'sum')[j % 4]
            if kind == 'chmin':
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                v = rng.randint(-1000000000, 1000000000)
                ops.append(('chmin', l, r, v))
            elif kind == 'delta':
                i = rng.randint(0, n - 1)
                d =