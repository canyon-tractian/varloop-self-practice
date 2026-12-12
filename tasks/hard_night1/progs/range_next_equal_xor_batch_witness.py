SPEC = '''
range_next_equal_xor_batch_witness(n, a, updates, queries)

You are given a binary array of length n. The list `updates` contains point assignments `(pos, value)`, applied in the order given. After all updates are applied, compute prefix XORs:

- `p[0] = 0`
- for `1 <= i <= n`, `p[i] = a[0] XOR a[1] XOR ... XOR a[i-1]`

Each query is `(pos, target)`, where `0 <= pos <= n` and `target` is 0 or 1. For that query, find the largest index `j` such that `0 <= j < pos` and `p[j] == target`. Append `j` to the answer list. If no such `j` exists, append `-1`.

Return a list of integers, one answer per query, in query order.

Rules:
- `a` has length `n`; every entry of `a` is 0 or 1.
- Every update is `(pos, value)` with `0 <= pos < n` and `value` in `{0, 1}`.
- Every query is `(pos, target)` with `0 <= pos <= n` and `target` in `{0, 1}`.
- The function must be deterministic.
- Input limits: `n`, `len(updates)`, and `len(queries)` are each at most 100000. A correct solution must handle the largest sizes in about a second.

Worked example:
`n = 4`, `a = [1, 0, 1, 0]`, `updates = [(1, 1)]`,
`queries = [(4, 0), (4, 1), (2, 1), (0, 0)]`.

After the update, `a = [1, 1, 1, 0]`, so `p = [0, 1, 0, 1, 1]`.
The answers are:
- `(4, 0)`: largest `j < 4` with `p[j] == 0` is `2`.
- `(4, 1)`: largest `j < 4` with `p[j] == 1` is `3`.
- `(2, 1)`: largest `j < 2` with `p[j] == 1` is `1`.
- `(0, 0)`: no `j` exists, so `-1`.

Return `[2, 3, 1, -1]`.
'''

ENTRY = "range_next_equal_xor_batch_witness"

def brute(n, a, updates, queries):
    arr = list(a)
    for pos, value in updates:
        arr[pos] = value
    p = [0] * (n + 1)
    cur = 0
    for i in range(n):
        cur ^= arr[i]
        p[i + 1] = cur
    answers = []
    for pos, target in queries:
        found = -1
        for j in range(0, pos):
            if p[j] == target:
                found = j
        answers.append(found)
    return answers

def gen_small(rng):
    cases = [
        (0, [], [], []),
        (1, [0], [], [(1, 0), (1, 1), (0, 0)]),
        (1, [1], [], [(1, 0), (1, 1)]),
        (2, [1, 1], [], [(2, 0), (2, 1), (1, 0), (1, 1), (0, 1)]),
        (2, [0, 0], [(0, 1)], [(2, 1), (2, 0), (1, 1)]),
        (3, [0, 0, 0], [(1, 1)], [(3, 1), (2, 1), (1, 1), (0, 0)]),
        (4, [1, 0, 0, 0], [], [(4, 1), (4, 0), (3, 1), (3, 0)]),
        (5, [1, 1, 1, 1, 1], [], [(5, 0), (5, 1), (4, 0), (4, 1)]),
        (3, [1, 1, 1], [(0, 0), (2, 1)], [(3, 0), (3, 1), (2, 0)]),
        (4, [0, 1, 0, 1], [(1, 0), (3, 0)], [(4, 1), (4, 0), (2, 1), (2, 0)]),
        (2, [1, 0], [(1, 1), (0, 1)], [(2, 0), (2, 1), (1, 0), (1, 1)]),
        (6, [0, 1, 0, 1, 0, 1], [(5, 0), (0, 1)], [(6, 0), (6, 1), (5, 0), (5, 1)]),
    ]
    for _ in range(20):
        n = rng.randint(0, 6)
        a = [rng.randint(0, 1) for _ in range(n)]
        updates = []
        for _ in range(rng.randint(0, 3)):
            if n == 0:
                break
            updates.append((rng.randrange(n), rng.randint(0, 1)))
        queries = []
        for _ in range(rng.randint(0, 5)):
            queries.append((rng.randint(0, n), rng.randint(0, 1)))
        cases.append((n, a, updates, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 100000
        a = [rng.randint(0, 1) for _ in range(n)]
        updates = [(rng.randrange(n), rng.randint(0, 1)) for _ in range(100000)]
        queries = [(rng.randint(0, n), rng.randint(0, 1)) for _ in range(100000)]
        cases.append((n, a, updates, queries))
    return cases
