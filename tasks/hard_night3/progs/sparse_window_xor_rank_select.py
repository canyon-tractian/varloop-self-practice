SPEC = '''
sparse_window_xor_rank_select(a, ops)

You are given an integer array `a` of length `n` and a list `ops` of operations applied in order.

Each operation is one of:
- `("set", i, v)`: set `a[i]` to `v`. If `i` is out of range, the operation is ignored.
- `("query", l, r, k)`: answer a query on the inclusive subarray `a[l:r+1]`.

For a query, consider all pairs `(i, j)` with `l <= i <= j <= r`. Compute `x = a[i] ^ a[j]`, where `^` is bitwise XOR. Let `count` be the number of such pairs, `count = (r-l+1) * (r-l+2) // 2`.

Return a list with one answer per query, in query order. For a valid query, return the `k`-th smallest XOR value, using 1-based indexing. If `l > r`, `l` or `r` is out of range, `k` is not an integer, or `k < 1` or `k > count`, return `None` for that query.

Input limits: `0 <= n <= 5000`, `0 <= len(ops) <= 10000`, values are integers from `0` to `63`, and `k` may be up to `12502500`. A correct solution must handle the largest sizes in about a second.

Worked example:
`a = [1, 2, 3]`
`ops = [("query", 0, 2, 1), ("set", 0, 0), ("query", 0, 2, 4)]`
returns `[0, 1]`.
'''

ENTRY = "sparse_window_xor_rank_select"

def brute(a, ops):
    arr = list(a)
    answers = []
    for op in ops:
        if op[0] == "set":
            _, i, v = op
            if 0 <= i < len(arr):
                arr[i] = v
            continue
        if op[0] == "query":
            _, l, r, k = op
            if l < 0 or r >= len(arr) or l > r:
                answers.append(None)
                continue
            values = []
            for i in range(l, r + 1):
                ai = arr[i]
                for j in range(i, r + 1):
                    values.append(ai ^ arr[j])
            if not isinstance(k, int) or isinstance(k, bool) or k < 1 or k > len(values):
                answers.append(None)
                continue
            values.sort()
            answers.append(values[k - 1])
            continue
        answers.append(None)
    return answers

def gen_small(rng):
    tuples = []
    tuples.append(([], [("query", 0, -1, 1)]))
    tuples.append(([9], [("query", 0, 0, 1), ("query", 0, 0, 2)]))
    tuples.append(([5, 5, 5], [("query", 0, 2, 6)]))
    tuples.append(([0, 63, 63, 0], [("query", 0, 3, 10)]))
    tuples.append(([1, 2, 3, 4], [("set", 1, 1), ("query", 0, 3, 5)]))
    tuples.append(([2, 3], [("query", 1, 0, 1)]))
    tuples.append(([4, 5], [("query", 0, 1, 4)]))
    tuples.append(([7, 7, 7, 7], [("set", 2, 0), ("query", 0, 3, 1)]))
    for _ in range(35):
        n = rng.randint(0, 5)
        a = [rng.randint(0, 63) for _ in range(n)]
        ops = []
        for _ in range(rng.randint(0, 6)):
            if n == 0 or rng.random() < 0.35:
                i = rng.randint(0, n - 1) if n else 0
                ops.append(("set", i, rng.randint(0, 63)))
            else:
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                m = r - l + 1
                count = m * (m + 1) // 2
                k = rng.randint(1, count + 1)
                ops.append(("query", l, r, k))
        tuples.append((a, ops))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 5000
        a = [rng.randint(0, 63) for _ in range(n)]
        ops = []
        for i in range(10000):
            if i % 2 == 0:
                idx = rng.randint(0, n - 1)
                ops.append(("set", idx, rng.randint(0, 63)))
            else:
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                m = r - l + 1
                count = m * (m + 1) // 2
                if rng.random() < 0.9:
                    k = rng.randint(1, count)
                else:
                    k = count + 1
                ops.append(("query", l, r, k))
        tuples.append((a, ops))
    return tuples
