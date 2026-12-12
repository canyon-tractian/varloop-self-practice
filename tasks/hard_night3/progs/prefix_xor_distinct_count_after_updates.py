SPEC = '''
prefix_xor_distinct_count_after_updates(a, updates)

You are given a dynamic array `a` of length `n`, where each `a[i]` is a nonnegative integer.
You are given `updates`, a list of `q` operations, each of the form `(l, r, v)` meaning:
for every index `i` with `l <= i <= r`, replace `a[i]` by `a[i] ^ v`.

After each update, compute the prefix XOR array `p` of length `n`:
    p[0] = a[0]
    p[i] = a[0] ^ a[1] ^ ... ^ a[i]

Return a list `out` of length `q`, where `out[j]` is the number of distinct values in `p` after the `(j+1)`-th update.

Input size limits:
- `0 <= n <= 40000`
- `0 <= q <= 40000`
- `0 <= a[i] < 2^20`
- `0 <= v < 2^20`
- `0 <= l <= r < n`
- The solution must handle the largest sizes in about one second.

Worked example:
    a = [1, 2, 3, 4]
    updates = [(0, 1, 1), (1, 3, 2)]

After update 1, `a = [0, 3, 3, 4]`, so `p = [0, 3, 0, 4]`, whose distinct values are `{0, 3, 4}`, giving `3`.
After update 2, `a = [0, 1, 1, 6]`, so `p = [0, 1, 0, 6]`, whose distinct values are `{0, 1, 6}`, giving `3`.

Return `[3, 3]`.
'''

ENTRY = "prefix_xor_distinct_count_after_updates"

def brute(a, updates):
    a = list(a)
    out = []
    for l, r, v in updates:
        for i in range(l, r + 1):
            a[i] ^= v
        p = []
        acc = 0
        for x in a:
            acc ^= x
            p.append(acc)
        out.append(len(set(p)))
    return out

def gen_small(rng):
    cases = [
        ([], []),
        ([0], []),
        ([7], [(0, 0, 5)]),
        ([1, 2, 3], [(0, 2, 1)]),
        ([5, 5, 5, 5], [(1, 2, 3), (0, 3, 3)]),
        ([0, 0, 0], [(0, 0, 1), (2, 2, 1), (0, 2, 2)]),
        ([9], [(0, 0, 0)]),
        ([1, 2, 3, 4], [(0, 1, 1), (1, 3, 2)]),
        ([3, 1, 4, 1, 5], [(0, 4, 7)]),
        ([2, 2, 2], [(0, 1, 2), (1, 2, 2)]),
        ([4, 1, 5, 9, 2, 6], [(2, 4, 3), (0, 5, 5), (1, 3, 1)]),
        ([8, 8, 8, 8, 8], [(0, 4, 15)]),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 6)
        a = [rng.randint(0, 7) for _ in range(n)]
        q = rng.randint(0, 4) if n else 0
        updates = []
        for _ in range(q):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            v = rng.randint(0, 7)
            updates.append((l, r, v))
        cases.append((a, updates))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 40000
        a = [rng.randint(0, (1 << 20) - 1) for _ in range(n)]
        q = 40000
        updates = []
        for _ in range(q):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            v = rng.randint(0, (1 << 20) - 1)
            updates.append((l, r, v))
        cases.append((a, updates))
    return cases
