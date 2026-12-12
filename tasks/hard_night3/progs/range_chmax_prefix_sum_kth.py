SPEC = '''
range_chmax_prefix_sum_kth(a, updates, queries)

You are given an integer array `a` and a sequence of range chmax updates, followed by point queries.

Definitions:
- `a` is a list of `n` integers, 0-based.
- An update is a tuple `(l, r, v)` with `0 <= l <= r < n`. It applies a range chmax operation: for every index `i` with `l <= i <= r`, set `a[i] = max(a[i], v)`.
- Updates are applied in the order given.
- A query is a tuple `(p, k)` with `0 <= p < n` and `1 <= k <= p + 1`. It asks for the `k`th largest value among `a[0..p]` after all updates, using 1-based rank from largest.
- Return a list of integers, one answer per query, in query order.
- If `a` is empty, then `updates` and `queries` are empty and the return value is `[]`.

Input size limits:
- `0 <= n <= 20000`
- `0 <= len(updates) <= 20000`
- `0 <= len(queries) <= 20000`
- array values and update values are integers in `[0, 10**9]`
- for every query, `1 <= k <= p + 1`
- a correct solution must handle the largest allowed inputs in about one second.

Worked example:
`a = [3, 1, 2]`
`updates = [(0, 1, 5)]`
`queries = [(2, 1), (2, 2), (2, 3)]`

After the update, the array is `[5, 5, 2]`. The kth largest values in the full prefix are:
- k=1: 5
- k=2: 5
- k=3: 2

Return value: `[5, 5, 2]`
'''

ENTRY = "range_chmax_prefix_sum_kth"

def brute(a, updates, queries):
    arr = list(a)
    for l, r, v in updates:
        for i in range(l, r + 1):
            if arr[i] < v:
                arr[i] = v
    answers = []
    for p, k in queries:
        values = sorted(arr[:p + 1], reverse=True)
        answers.append(values[k - 1])
    return answers

def gen_small(rng):
    tuples = [
        ([], [], []),
        ([7], [], [(0, 1)]),
        ([5, 5, 5], [], [(2, 1), (2, 2), (2, 3)]),
        ([1, 2, 3], [(0, 2, 10)], [(2, 1), (2, 2), (2, 3)]),
        ([10, 0, 10], [(0, 2, 5)], [(2, 2)]),
        ([0, 0, 0, 0], [(1, 2, 9)], [(3, 1), (3, 2), (3, 3), (3, 4)]),
        ([100, 1, 100, 1], [(0, 3, 50)], [(3, 1), (3, 2), (3, 3), (3, 4)]),
        ([3, 1, 2], [(0, 1, 2), (1, 2, 3)], [(2, 1), (2, 2), (2, 3)]),
        ([9, 8, 7, 6, 5], [(1, 3, 100)], [(4, 1), (4, 2), (4, 3), (4, 4), (4, 5)]),
        ([4, 4, 1, 1], [(0, 3, 2)], [(3, 1), (3, 2), (3, 3), (3, 4)]),
    ]
    for _ in range(20):
        n = rng.randint(1, 6)
        a = [rng.randint(0, 10) for _ in range(n)]
        updates = []
        for _ in range(rng.randint(0, 4)):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            v = rng.randint(0, 10)
            updates.append((l, r, v))
        queries = []
        for _ in range(rng.randint(1, 4)):
            p = rng.randint(0, n - 1)
            k = rng.randint(1, p + 1)
            queries.append((p, k))
        tuples.append((a, updates, queries))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 20000
        a = [rng.randint(0, 10 ** 9) for _ in range(n)]
        updates = []
        for _ in range(20000):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            v = rng.randint(0, 10 ** 9)
            updates.append((l, r, v))
        queries = []
        for _ in range(20000):
            p = rng.randint(0, n - 1)
            k = rng.randint(1, p + 1)
            queries.append((p, k))
        tuples.append((a, updates, queries))
    return tuples
