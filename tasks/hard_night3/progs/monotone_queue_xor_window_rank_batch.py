import functools

SPEC = '''
monotone_queue_xor_window_rank_batch(a, k, updates, queries)

Given a list `a` of `n` integers, a window size `k`, a list of point replacements `updates`, and a list of window start indices `queries`, return a list of integers.

Rules:
- `0 <= a[i] <= 255` for every element.
- If `n == 0`, return `[]`.
- Otherwise `1 <= k <= n`.
- Each update is a tuple `(pos, value)` with `0 <= pos < n` and `0 <= value <= 255`. Updates are applied to `a` in the order given.
- Each query is a valid window start index `q` with `0 <= q <= n - k`.
- After all updates, compute `x_i = xor(a[i:i+k])` for every `i` from `0` to `n - k`.
- For a query `q`, let `x = x_q`. Its rank is:
  `1 + count(i : x_i < x) + count(i < q : x_i == x)`.
- Return the ranks for all queries, in query order.

Input size limits:
- `n <= 4000`
- `1 <= k <= n`
- `len(updates) <= 1500`
- `len(queries) <= 1500`
- all array values and replacement values are in `[0, 255]`
- a correct solution must handle the largest allowed inputs in about a second.

Worked example:
`a = [1, 2, 3]`, `k = 2`, `updates = []`, `queries = [0, 1]`.
Window xors are `x_0 = 1 ^ 2 = 3` and `x_1 = 2 ^ 3 = 1`.
Rank of `x_0 = 3` is `2`; rank of `x_1 = 1` is `1`.
Return `[2, 1]`.
'''

ENTRY = "monotone_queue_xor_window_rank_batch"

def brute(a, k, updates, queries):
    arr = list(a)
    for pos, value in updates:
        arr[pos] = value
    n = len(arr)
    if n == 0:
        return []
    xors = [
        functools.reduce(lambda acc, v: acc ^ v, arr[i:i + k], 0)
        for i in range(0, n - k + 1)
    ]
    result = []
    for q in queries:
        x = xors[q]
        rank = 1
        for y in xors:
            if y < x:
                rank += 1
        for j in range(q):
            if xors[j] == x:
                rank += 1
        result.append(rank)
    return result

def gen_small(rng):
    cases = [
        ([], 1, [], []),
        ([5], 1, [], [0]),
        ([5], 1, [(0, 7)], [0]),
        ([1, 2, 3], 2, [], [0, 1]),
        ([1, 1, 1], 2, [], [0, 1]),
        ([255, 255], 2, [], [0]),
        ([7, 7, 7, 7], 2, [(0, 0)], [0, 1, 2]),
    ]
    for _ in range(20):
        n = rng.randint(0, 5)
        if n == 0:
            cases.append(([], 1, [], []))
            continue
        k = rng.randint(1, n)
        a = [rng.randint(0, 255) for _ in range(n)]
        updates = [
            (rng.randrange(n), rng.randint(0, 255))
            for _ in range(rng.randint(0, 2))
        ]
        queries = [
            rng.randrange(n - k + 1)
            for _ in range(rng.randint(0, 3))
        ]
        cases.append((a, k, updates, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 4000
        k = rng.choice([2000, 2500, 3000])
        a = [rng.randint(0, 255) for _ in range(n)]
        updates = [
            (rng.randrange(n), rng.randint(0, 255))
            for _ in range(1500)
        ]
        queries = [
            rng.randrange(n - k + 1)
            for _ in range(1500)
        ]
        cases.append((a, k, updates, queries))
    return cases
