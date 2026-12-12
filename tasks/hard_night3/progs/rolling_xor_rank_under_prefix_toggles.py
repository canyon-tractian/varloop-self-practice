SPEC = '''
rolling_xor_rank_under_prefix_toggles(a, toggles, queries)

Given a binary array `a` of length `n`, apply every toggle operation in order.
Each toggle is a tuple `(k, b)` meaning: for every index `i` with `0 <= i < k`,
xor `b` into `a[i]`. `k` is between `0` and `n`, and `b` is `0` or `1`.

After all toggles, compute the rolling prefix xor values
`p[i] = a[0] xor a[1] xor ... xor a[i]` for `i = 0..n-1`.

Order all indices by the key `(p[i], i)`, ascending by `p[i]` and then by index.
For each query index `q`, return its 0-based rank in that ordering: the number of
indices `j` whose key is strictly less than `(p[q], q)`.

Return a list of integers, one per query, in the same order as `queries`.

Limits: `n`, the number of toggles, and the number of queries are each at most
150000. All query indices are valid. A correct solution must handle the largest
inputs in about one second.

Worked example:
`a = [0, 1, 1]`, `toggles = [(2, 1)]`, `queries = [0, 1, 2]`.
After the toggle, `a = [1, 0, 1]`, so `p = [1, 1, 0]`.
Keys are `(1, 0)`, `(1, 1)`, `(0, 2)`.
Ranks are `[1, 2, 0]`.
'''

ENTRY = "rolling_xor_rank_under_prefix_toggles"

def brute(a, toggles, queries):
    arr = list(a)
    for k, b in toggles:
        for i in range(k):
            arr[i] ^= b
    p = []
    acc = 0
    for x in arr:
        acc ^= x
        p.append(acc)
    keys = [(p[i], i) for i in range(len(arr))]
    ranks = []
    for q in queries:
        key = keys[q]
        rank = 0
        for j in range(len(keys)):
            if keys[j] < key:
                rank += 1
        ranks.append(rank)
    return ranks

def gen_small(rng):
    cases = [
        ([], [], []),
        ([0], [], [0]),
        ([1], [], [0]),
        ([0, 1], [], [0, 1]),
        ([1, 1], [], [0, 1]),
        ([0, 0, 0], [], [0, 1, 2]),
        ([1, 0, 1], [], [0, 1, 2]),
        ([0, 0, 0], [(2, 1)], [0, 1, 2]),
        ([1, 1, 1, 1], [(4, 1)], [0, 1, 2, 3]),
        ([0, 1, 0, 1], [(1, 1), (3, 1)], [0, 1, 2, 3]),
        ([1, 0, 1, 0], [(0, 1), (4, 0)], [0, 1, 2, 3]),
        ([0, 0], [(2, 1), (2, 1)], [0, 1]),
    ]
    while len(cases) < 28:
        n = rng.randint(0, 5)
        a = [rng.randint(0, 1) for _ in range(n)]
        toggles = []
        for _ in range(rng.randint(0, 3)):
            toggles.append((rng.randint(0, n), rng.randint(0, 1)))
        queries = [rng.randrange(n) for _ in range(rng.randint(0, 4))] if n else []
        cases.append((a, toggles, queries))
    return cases[:30]

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 150000
        a = [rng.randint(0, 1) for _ in range(n)]
        toggles = [(rng.randint(0, n), rng.randint(0, 1)) for _ in range(150000)]
        queries = [rng.randrange(n) for _ in range(150000)]
        cases.append((a, toggles, queries))
    return cases
