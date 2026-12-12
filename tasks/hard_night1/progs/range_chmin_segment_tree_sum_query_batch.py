import random

SPEC = '''
range_chmin_segment_tree_sum_query_batch(a, ops)

Given an integer array `a` of length `n` and a list `ops` of operations, apply the operations in the given offline order.

Each operation is one of:
- `('chmin', l, r, v)`: for every index `i` with `l <= i <= r`, replace `a[i]` by `min(a[i], v)`.
- `('sum', l, r)`: query the sum of `a[l], a[l+1], ..., a[r]` after all previous operations have been applied.

Indices are 0-based and inclusive. `chmin` operations produce no output. Return a list of integers: the answer to each `sum` operation, in the order those operations appear in `ops`.

Input size limits:
- `0 <= n <= 200000`
- `0 <= len(ops) <= 200000`
- `0 <= a[i] <= 10**9`
- `0 <= v <= 10**9`
- For every operation, `0 <= l <= r < n`.
- The solution must handle the largest sizes in about one second.

Worked example:
`a = [5, 3, 8, 1]`
`ops = [('chmin', 0, 2, 4), ('sum', 0, 3), ('chmin', 1, 3, 2), ('sum', 0, 3)]`
After the first `chmin`, the array is `[4, 3, 4, 1]`; the first sum is `12`.
After the second `chmin`, the array is `[4, 2, 2, 1]`; the second sum is `9`.
Return `[12, 9]`.
'''

ENTRY = "range_chmin_segment_tree_sum_query_batch"

def brute(a, ops):
    arr = list(a)
    out = []
    for op in ops:
        if op[0] == 'chmin':
            _, l, r, v = op
            for i in range(l, r + 1):
                if arr[i] > v:
                    arr[i] = v
        elif op[0] == 'sum':
            _, l, r = op
            out.append(sum(arr[l:r + 1]))
        else:
            raise ValueError('unknown operation')
    return out

def gen_small(rng):
    cases = [
        ([], []),
        ([0], []),
        ([7], [('sum', 0, 0)]),
        ([5], [('chmin', 0, 0, 9), ('sum', 0, 0)]),
        ([5], [('chmin', 0, 0, 3), ('sum', 0, 0)]),
        ([4, 4, 4], [('chmin', 0, 2, 2), ('sum', 0, 2)]),
        ([10 ** 9, 0, 10 ** 9], [('chmin', 0, 2, 0), ('sum', 0, 2)]),
        ([2, 1, 3, 1], [('chmin', 0, 3, 2), ('sum', 0, 3)]),
        ([9, 8, 7, 6, 5], [('sum', 0, 4), ('chmin', 1, 3, 1), ('sum', 0, 4)]),
        ([1, 2, 3, 4, 5], [('chmin', 2, 4, 100), ('sum', 0, 4)]),
        ([3, 3, 3, 3], [('chmin', 0, 1, 3), ('sum', 0, 3)]),
        ([6, 1, 6, 1], [('chmin', 0, 3, 5), ('sum', 0, 3)]),
    ]
    for _ in range(30):
        n = rng.randint(0, 7)
        a = [rng.randint(0, 20) for _ in range(n)]
        ops = []
        if n > 0:
            q = rng.randint(0, 12)
            for _ in range(q):
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                if rng.random() < 0.45:
                    ops.append(('chmin', l, r, rng.randint(0, 20)))
                else:
                    ops.append(('sum', l, r))
        cases.append((a, ops))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        a = [rng.randint(0, 10 ** 9) for _ in range(n)]
        ops = []
        for _ in range(200000):
            l = rng.randrange(n)
            r = rng.randint(l, n - 1)
            if rng.random() < 0.5:
                ops.append(('chmin', l, r, rng.randint(0, 10 ** 9)))
            else:
                ops.append(('sum', l, r))
        cases.append((a, ops))
    return cases
