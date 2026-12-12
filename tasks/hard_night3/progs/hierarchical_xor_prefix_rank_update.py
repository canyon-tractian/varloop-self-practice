import random

SPEC = '''
hierarchical_xor_prefix_rank_update(a, ops, queries)

Given a binary array `a` and a sequence of range updates, answer point prefix-rank queries after all updates are applied.

Signature:
    hierarchical_xor_prefix_rank_update(a, ops, queries)

Rules:
    - `a` is a list of `n` integers, each initially 0 or 1.
    - `ops` is a list of tuples `(kind, l, r, b)`, applied in order.
        - `kind` is either `"xor"` or `"add"`.
        - `0 <= l <= r < n`.
        - `b` is a nonnegative integer.
        - For `"xor"`, for every `i` in `[l, r]`, set `a[i] = a[i] ^ b` (bitwise xor).
        - For `"add"`, for every `i` in `[l, r]`, set `a[i] = (a[i] + b) % 2`.
    - `queries` is a list of integers `i` with `0 <= i < n`.
    - Return a list of integers, one per query, where the answer for query `i` is the number of indices `j` with `0 <= j <= i` such that `a[j] == 1` after all operations.

Input size limits:
    - `0 <= n <= 200000`
    - `len(ops) <= 200000`
    - `len(queries) <= 200000`
    - `0 <= b <= 1000000000`
    - The solution must handle the largest sizes in about one second.

Worked example:
    a = [1, 0, 1, 1]
    ops = [("xor", 0, 2, 1), ("add", 1, 3, 1)]
    queries = [0, 1, 2, 3]
    After the operations, a = [0, 0, 1, 0].
    Return [0, 0, 1, 1].
'''

ENTRY = "hierarchical_xor_prefix_rank_update"

def brute(a, ops, queries):
    arr = list(a)
    for op in ops:
        kind, l, r, b = op
        for i in range(l, r + 1):
            if kind == "xor":
                arr[i] ^= b
            elif kind == "add":
                arr[i] = (arr[i] + b) % 2
            else:
                raise ValueError("unknown operation kind")
    return [sum(1 for x in arr[:i + 1] if x == 1) for i in queries]

def gen_small(rng):
    tuples = [
        ([], [], []),
        ([0], [], [0]),
        ([1], [], [0]),
        ([1, 1, 1], [], [0, 1, 2]),
        ([0, 0, 0], [], [0, 1, 2]),
        ([1, 0, 1], [("xor", 0, 2, 1)], [0, 1, 2]),
        ([0, 1, 0], [("add", 0, 2, 1)], [0, 1, 2]),
        ([1, 0], [("xor", 0, 1, 2)], [0, 1]),
        ([0, 1], [("xor", 0, 1, 3)], [0, 1]),
        ([1, 1], [("add", 0, 1, 2)], [0, 1]),
        ([1, 0, 1, 0], [("xor", 1, 2, 1), ("add", 0, 3, 1)], [0, 1, 2, 3]),
        ([0, 0, 0, 0], [("xor", 0, 3, 1), ("add", 0, 3, 1)], [0, 1, 2, 3]),
        ([1, 1, 0, 0], [("add", 0, 1, 1), ("xor", 2, 3, 1)], [0, 1, 2, 3]),
        ([1, 0, 0, 1], [("xor", 0, 3, 0)], [0, 1, 2, 3]),
        ([0, 1, 1, 0], [("add", 1, 2, 3)], [0, 1, 2, 3]),
    ]
    while len(tuples) < 30:
        n = rng.randint(0, 6)
        a = [rng.randint(0, 1) for _ in range(n)]
        ops = []
        for _ in range(rng.randint(0, 4)):
            if n == 0:
                break
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            kind = rng.choice(["xor", "add"])
            b = rng.choice([0, 1, 2, 3, 5, 7])
            ops.append((kind, l, r, b))
        if n == 0:
            queries = []
        else:
            queries = [rng.randint(0, n - 1) for _ in range(rng.randint(0, 5))]
        tuples.append((a, ops, queries))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 200000
        a = [rng.randint(0, 1) for _ in range(n)]
        ops = []
        for _ in range(200000):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            kind = rng.choice(["xor", "add"])
            b = rng.randint(0, 1000000000)
            ops.append((kind, l, r, b))
        queries = [rng.randint(0, n - 1) for _ in range(200000)]
        tuples.append((a, ops, queries))
    return tuples
