SPEC = '''
Task: segment_tree_beats_range_chmin_query(a, ops) -> int

Maintain an array `a` of `n` nonnegative integers and process operations.
Each operation in `ops` is a tuple `(l, r, x)` with 0-based inclusive indices `l <= r < n` and `0 <= x <= 10**9`.
The operation is a range chmin: for every index `i` in `[l, r]`, set `a[i] = min(a[i], x)`.
After all operations are processed, return the sum of the final array as an integer.

Rules:
- `a` may be empty; then `ops` must be empty and the return value is `0`.
- Indices are 0-based and inclusive.
- Values and operation bounds are valid for the given `n`.
- The input size limits are `n <= 50000`, `len(ops) <= 50000`, and all values are between `0` and `10**9`.
- A correct solution must handle the largest sizes in about one second.

Worked example:
`a = [5, 1, 4, 4, 2]`
`ops = [(0, 4, 3), (1, 3, 2)]`
After `(0, 4, 3)`: `[3, 1, 3, 3, 2]`.
After `(1, 3, 2)`: `[3, 1, 2, 2, 2]`.
Return `10`.
'''

ENTRY = "segment_tree_beats_range_chmin_query"

def brute(a, ops):
    b = list(a)
    for op in ops:
        l, r, x = op
        for i in range(l, r + 1):
            if b[i] > x:
                b[i] = x
    return sum(b)

def gen_small(rng):
    cases = [
        ([], []),
        ([0], []),
        ([7], [(0, 0, 3)]),
        ([7], [(0, 0, 9)]),
        ([5, 5, 5], [(0, 2, 2)]),
        ([2, 9, 2, 9], [(0, 3, 5)]),
        ([10 ** 9, 0, 10 ** 9], [(0, 2, 10 ** 9)]),
        ([10 ** 9, 10 ** 9, 10 ** 9], [(0, 2, 0)]),
        ([3, 1, 4, 1, 5, 9], [(0, 5, 2), (1, 4, 4)]),
        ([1, 2, 3, 4, 5], [(2, 2, 0)]),
        ([8, 8, 8, 8], [(0, 3, 1), (1, 2, 100)]),
        ([4, 4, 4, 4, 4], [(0, 4, 4)]),
        ([6, 6, 6], [(0, 1, 5), (1, 2, 7)]),
        ([0, 0, 0, 0], [(0, 3, 10 ** 9)]),
        ([9, 8, 7, 6, 5], [(0, 4, 6), (0, 4, 7)]),
    ]
    while len(cases) < 26:
        n = rng.randint(1, 7)
        a = [rng.randint(0, 20) for _ in range(n)]
        m = rng.randint(0, 4)
        ops = []
        for _ in range(m):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            x = rng.randint(0, 20)
            ops.append((l, r, x))
        cases.append((a, ops))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 50000
        a = [rng.randint(0, 10 ** 9) for _ in range(n)]
        q = 50000
        ops = []
        for _ in range(q):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            x = rng.randint(0, 10 ** 9)
            ops.append((l, r, x))
        cases.append((a, ops))
    return cases
