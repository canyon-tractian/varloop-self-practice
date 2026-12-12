import random

SPEC = '''
range_chmin_xor_prefix_rank_batch(a, queries)

Given a static integer array `a` of length `n`, process `queries` in order and return a list of integers containing the answer to every `('kth_prefix', p, k)` query, in query order.

Arguments:
- `a`: list of `n` integers.
- `queries`: list of operation tuples.

Operations:
- `('xor_chmin', l, r, x)`: for every index `i` with `l <= i <= r`, replace `a[i]` by `min(a[i], a[i] ^ x)`.
- `('kth_prefix', p, k)`: find the `k`-th smallest value among `a[0..p]` inclusive, where `k` is 1-based. Append that value to the output list.

Rules:
- `0 <= n <= 40000`.
- `0 <= len(queries) <= 40000`.
- `0 <= a[i] <= 15`.
- `0 <= x <= 15`.
- For `('xor_chmin', l, r, x)`: `0 <= l <= r < n`.
- For `('kth_prefix', p, k)`: `0 <= p < n` and `1 <= k <= p + 1`.
- Updates persist for later queries.
- Return only the list of answers to `('kth_prefix', p, k)` queries.
- The solution must handle the largest sizes in about a second.

Worked example:
`a = [3, 1, 2, 3]`
`queries = [('xor_chmin', 0, 3, 1), ('kth_prefix', 3, 2), ('kth_prefix', 1, 1)]`

After `('xor_chmin', 0, 3, 1)`, the array becomes `[2, 0, 2, 2]`.
The answers are `[2, 0]`.
'''

ENTRY = "range_chmin_xor_prefix_rank_batch"


def brute(a, queries):
    arr = list(a)
    out = []
    for q in queries:
        op = q[0]
        if op == 'xor_chmin':
            _, l, r, x = q
            for i in range(l, r + 1):
                arr[i] = min(arr[i], arr[i] ^ x)
        elif op == 'kth_prefix':
            _, p, k = q
            vals = sorted(arr[:p + 1])
            out.append(vals[k - 1])
        else:
            raise ValueError(f"unknown operation: {op}")
    return out


def gen_small(rng):
    cases = [
        ([], []),
        ([5], [('kth_prefix', 0, 1)]),
        ([7, 7, 7], [('kth_prefix', 2, 2), ('kth_prefix', 2, 3)]),
        ([0, 15, 0, 15], [('xor_chmin', 0, 3, 15), ('kth_prefix', 3, 1), ('kth_prefix', 3, 4)]),
        ([3, 1, 2, 3], [('xor_chmin', 0, 3, 1), ('kth_prefix', 3, 2), ('kth_prefix', 1, 1)]),
        ([15], [('xor_chmin', 0, 0, 15), ('kth_prefix', 0, 1)]),
        ([0], [('xor_chmin', 0, 0, 15), ('kth_prefix', 0, 1)]),
    ]
    for _ in range(35):
        n = rng.randint(0, 8)
        a = [rng.randint(0, 15) for _ in range(n)]
        queries = []
        if n > 0:
            for _ in range(rng.randint(0, 10)):
                if rng.random() < 0.5:
                    l = rng.randint(0, n - 1)
                    r = rng.randint(l, n - 1)
                    queries.append(('xor_chmin', l, r, rng.randint(0, 15)))
                else:
                    p = rng.randint(0, n - 1)
                    k = rng.randint(1, p + 1)
                    queries.append(('kth_prefix', p, k))
        cases.append((a, queries))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 40000
        q = 40000
        a = [rng.randint(0, 15) for _ in range(n)]
        queries = []
        for _ in range(q):
            if rng.random() < 0.55:
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                queries.append(('xor_chmin', l, r, rng.randint(0, 15)))
            else:
                p = rng.randint(0, n - 1)
                k = rng.randint(1, p + 1)
                queries.append(('kth_prefix', p, k))
        cases.append((a, queries))
    return cases
