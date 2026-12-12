SPEC = '''
range_chmax_xor_sum_query_batch(a, ops)

You are given a dynamic array `a` of length `n` and a sequence of operations `ops`.

Operation forms:
- `('chmax', l, r, v)`: for every index `i` with `l <= i <= r`, set `a[i] = max(a[i], v)`.
- `('xor_sum', l, r)`: query the current values on `a[l..r]` and append `(xor, sum)` to the answer list, where `xor` is the bitwise XOR of `a[l], ..., a[r]` and `sum` is the ordinary sum of `a[l], ..., a[r]`.

Return a list containing one `(xor, sum)` tuple for each `('xor_sum', l, r)` operation, in the order those operations appear.

Input limits:
- `0 <= n <= 200000`
- `0 <= len(ops) <= 200000`
- `0 <= l <= r < n`
- `0 <= a[i] < 2**30`
- `0 <= v < 2**30`
- The solution must handle the largest sizes in about one second.

Worked example:
`a = [1, 2, 3, 4]`
`ops = [('chmax', 0, 2, 10), ('xor_sum', 0, 3), ('chmax', 1, 3, 5), ('xor_sum', 0, 3)]`

After the first chmax, `a = [10, 10, 10, 4]`.
The first xor_sum returns `(14, 34)`.
After the second chmax, `a = [10, 10, 10, 5]`.
The second xor_sum returns `(15, 35)`.

Return value: `[(14, 34), (15, 35)]`
'''

ENTRY = "range_chmax_xor_sum_query_batch"

def brute(a, ops):
    arr = list(a)
    ans = []
    for op in ops:
        if op[0] == 'chmax':
            _, l, r, v = op
            for i in range(l, r + 1):
                if arr[i] < v:
                    arr[i] = v
        elif op[0] == 'xor_sum':
            _, l, r = op
            x = 0
            s = 0
            for i in range(l, r + 1):
                x ^= arr[i]
                s += arr[i]
            ans.append((x, s))
        else:
            raise ValueError("unknown operation")
    return ans

def gen_small(rng):
    cases = [
        ([], []),
        ([0], [('xor_sum', 0, 0)]),
        ([7], [('chmax', 0, 0, 3), ('xor_sum', 0, 0)]),
        ([5, 5, 5], [('chmax', 0, 2, 9), ('xor_sum', 0, 2)]),
        ([1, 9, 2, 8], [('chmax', 0, 3, 5), ('xor_sum', 0, 3)]),
        ([0, 0, 0, 0], [('chmax', 0, 3, 0), ('xor_sum', 0, 3)]),
        ([2**30 - 1], [('chmax', 0, 0, 0), ('xor_sum', 0, 0)]),
        ([3, 1, 4, 1, 5], [('chmax', 1, 3, 10), ('xor_sum', 0, 4)]),
        ([4, 4, 4, 4], [('chmax', 0, 3, 4), ('xor_sum', 0, 3)]),
        ([6, 2, 8, 1], [('chmax', 0, 1, 7), ('chmax', 2, 3, 7), ('xor_sum', 0, 3)]),
        ([1, 2, 3], [('xor_sum', 0, 2), ('chmax', 0, 2, 100), ('xor_sum', 0, 2)]),
        ([9, 9, 9, 9, 9], [('chmax', 0, 4, 9), ('xor_sum', 0, 4)]),
    ]
    for _ in range(28):
        n = rng.randint(0, 5)
        a = [rng.randint(0, 20) for _ in range(n)]
        ops = []
        for _ in range(rng.randint(0, 6)):
            if n == 0:
                break
            if rng.random() < 0.5:
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                v = rng.randint(0, 20)
                ops.append(('chmax', l, r, v))
            else:
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                ops.append(('xor_sum', l, r))
        cases.append((a, ops))
    return cases

def gen_large(rng):
    n = 200000

    a1 = [rng.randint(0, 2**30 - 1) for _ in range(n)]
    ops1 = []
    for i in range(100000):
        l = rng.randint(0, n - 1)
        r = rng.randint(l, n - 1)
        if i % 2 == 0:
            ops1.append(('chmax', l, r, rng.randint(0, 2**30 - 1)))
        else:
            ops1.append(('xor_sum', l, r))

    a2 = [0] * n
    ops2 = [('chmax', 0, n - 1, 123456)] * 100000

    a3 = [rng.randint(0, 2**30 - 1) for _ in range(n)]
    ops3 = []
    for _ in range(150000):
        l = rng.randint(0, n - 1)
        r = rng.randint(l, n - 1)
        ops3.append(('chmax', l, r, rng.randint(0, 2**30 - 1)))
    for _ in range(50000):
        l = rng.randint(0, n - 1)
        r = rng.randint(l, n - 1)
        ops3.append(('xor_sum', l, r))

    return [(a1, ops1), (a2, ops2), (a3, ops3)]
