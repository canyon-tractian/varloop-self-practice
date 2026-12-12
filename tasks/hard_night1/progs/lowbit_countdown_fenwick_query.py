SPEC = '''
lowbit_countdown_fenwick_query(a, queries)

Given a list `a` of `n` positive integers and a list `queries` of `q` query tuples `(l, r, p)`, answer each query in order.

Definitions:
- `lowbit(x)` is the largest power of two dividing positive integer `x`, equivalently `x & -x`.
- Indices are 0-based and inclusive: query `(l, r, p)` considers `a[l:r + 1]`.
- `p` is always a power of two.
- The answer to a query is the number of elements `x` in `a[l:r + 1]` such that `lowbit(x) == p`.

Return value:
- A list of `q` integers, one answer per query, in the same order as `queries`.

Input limits:
- `0 <= n <= 100000`
- `0 <= q <= 100000`
- `1 <= a[i] <= 2**20`
- `p` is one of `1, 2, 4, ..., 2**20`
- For every query, `0 <= l <= r < n`
- The solution must handle the largest sizes in about a second.

Worked example:
`a = [12, 3, 8, 6, 5]`
`queries = [(0, 4, 1), (0, 4, 2), (0, 4, 4), (0, 4, 8), (0, 2, 1)]`

Lowbits are `[4, 1, 8, 2, 1]`.
Answers are `[2, 1, 1, 1, 1]`.
'''

ENTRY = "lowbit_countdown_fenwick_query"


def brute(a, queries):
    answers = []
    for l, r, p in queries:
        count = 0
        for x in a[l:r + 1]:
            if x & -x == p:
                count += 1
        answers.append(count)
    return answers


def gen_small(rng):
    cases = [
        ([], []),
        ([5], [(0, 0, 1)]),
        ([5], [(0, 0, 2)]),
        ([6], [(0, 0, 2)]),
        ([8], [(0, 0, 8)]),
        ([12, 3, 8, 6, 5], [(0, 4, 1), (0, 4, 2), (0, 4, 4), (0, 4, 8), (0, 2, 1)]),
        ([1, 1, 1], [(0, 2, 1)]),
        ([2, 4, 8, 16], [(0, 3, 2), (0, 3, 4), (0, 3, 8), (0, 3, 16)]),
        ([2, 6, 10, 14], [(0, 3, 2)]),
        ([4, 12, 20, 28], [(0, 3, 4)]),
        ([2, 4, 6, 8], [(0, 3, 4)]),
        ([2 ** 20], [(0, 0, 2 ** 20)]),
        ([2 ** 20 - 1], [(0, 0, 1)]),
        ([2 ** 20, 2 ** 20 - 1], [(0, 1, 2 ** 20), (0, 1, 1)]),
        ([9, 18, 36], [(0, 2, 2)]),
        ([7, 14, 28, 56], [(0, 3, 2), (0, 3, 4), (0, 3, 8), (0, 3, 16)]),
        ([1024, 1536], [(0, 1, 512)]),
        ([2 ** 20, 2 ** 19, 2 ** 18], [(0, 2, 2 ** 20), (0, 2, 2 ** 19), (0, 2, 2 ** 18)]),
        ([3, 5, 7, 9], [(0, 3, 1)]),
        ([2, 8, 32, 128], [(0, 3, 2), (0, 3, 8), (0, 3, 32), (0, 3, 128)]),
        ([2 ** 20, 2 ** 20, 2 ** 19], [(0, 2, 2 ** 20), (0, 2, 2 ** 19)]),
        ([2 ** 20 - 2], [(0, 0, 2)]),
    ]
    powers = [1, 2, 4, 8, 16, 32]
    for _ in range(10):
        n = rng.randint(0, 6)
        a = [rng.randint(1, 32) for _ in range(n)]
        queries = []
        if n > 0:
            q = rng.randint(0, 4)
            for _ in range(q):
                l = rng.randrange(n)
                r = rng.randrange(l, n)
                p = rng.choice(powers)
                queries.append((l, r, p))
        cases.append((a, queries))
    return cases


def gen_large(rng):
    powers = [1 << i for i in range(21)]
    cases = []
    for _ in range(3):
        n = 100000
        q = 100000
        a = [rng.randint(1, 2 ** 20) for _ in range(n)]
        queries = []
        for _ in range(q):
            l = rng.randrange(n)
            r = rng.randrange(l, n)
            p = rng.choice(powers)
            queries.append((l, r, p))
        cases.append((a, queries))
    return cases
