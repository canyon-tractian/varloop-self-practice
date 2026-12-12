import math

SPEC = '''
rolling_gcd_floor_distance_query(values, updates, queries, k)

Maintain a mutable array `a` of positive integers. Initially `a` is `values`.
Apply every update `(i, x)` in `updates`, in the given order, by setting
`a[i] = x`. Then answer every query `(l, r)` in `queries`, in the given
order, using the array after all updates.

For a query `(l, r)`, with `0 <= l <= r < len(a)`:
- let `g` be the greatest common divisor of `a[l], a[l+1], ..., a[r]`;
- let `c` be the number of indices `i` in `[l, r]` such that `a[i] % k == 0`;
- return `(g // k) + c`, where `//` is floor division.

Return a list of integers, one answer per query, in query order.

Constraints:
- `0 <= len(values) <= 200000`; every value is an integer from 1 to 1000000000.
- `0 <= len(updates) <= 200000`; each update index is valid and each new value is from 1 to 1000000000.
- `0 <= len(queries) <= 200000`; each query satisfies `0 <= l <= r < len(values)`.
- `1 <= k <= 1000000000`.
- The solution must handle the largest sizes in about a second.

Worked example:
values = [12, 18, 24]
updates = [(1, 30)]
queries = [(0, 2), (1, 1)]
k = 6
After the update, a = [12, 30, 24].
Query (0, 2): g = gcd(12, 30, 24) = 6, c = 3, answer = (6 // 6) + 3 = 4.
Query (1, 1): g = 30, c = 1, answer = (30 // 6) + 1 = 6.
Return [4, 6].
'''

ENTRY = "rolling_gcd_floor_distance_query"

def brute(values, updates, queries, k):
    a = list(values)
    for i, x in updates:
        a[i] = x
    answers = []
    for l, r in queries:
        g = 0
        for i in range(l, r + 1):
            g = math.gcd(g, a[i])
        c = 0
        for i in range(l, r + 1):
            if a[i] % k == 0:
                c += 1
        answers.append((g // k) + c)
    return answers

def gen_small(rng):
    cases = [
        ([], [], [], 1),
        ([7], [], [(0, 0)], 3),
        ([10], [(0, 20)], [(0, 0)], 5),
        ([6, 10, 15], [], [(0, 2)], 5),
        ([12, 18, 24], [(1, 30)], [(0, 2), (1, 1)], 6),
        ([9, 9, 9], [], [(0, 2)], 3),
        ([1], [], [(0, 0)], 1000000000),
        ([1000000000], [], [(0, 0)], 1000000000),
        ([2, 4, 8, 16], [(2, 12)], [(0, 3)], 4),
        ([5, 10, 15, 20], [(1, 7)], [(0, 3)], 5),
        ([8, 12, 20], [(0, 24)], [(0, 2)], 4),
        ([3, 6, 9, 12, 15], [(4, 30)], [(0, 4)], 3),
        ([1, 2, 3, 4, 5], [], [(0, 4), (1, 3), (2, 2)], 2),
        ([1000000000, 1000000000], [(0, 999999999)], [(0, 1)], 999999999),
        ([7, 14, 21, 28], [(3, 7)], [(0, 3), (1, 2)], 7),
    ]
    while len(cases) < 25:
        n = rng.randint(1, 6)
        values = [rng.randint(1, 30) for _ in range(n)]
        m = rng.randint(0, 4)
        updates = [(rng.randrange(n), rng.randint(1, 30)) for _ in range(m)]
        q = rng.randint(1, 4)
        queries = []
        for _ in range(q):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            queries.append((l, r))
        k = rng.randint(1, 10)
        cases.append((values, updates, queries, k))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        values = [rng.randint(1, 1000000000) for _ in range(n)]
        m = 200000
        updates = [(rng.randrange(n), rng.randint(1, 1000000000)) for _ in range(m)]
        q = 200000
        queries = []
        for _ in range(q):
            l = rng.randrange(n)
            r = rng.randint(l, n - 1)
            queries.append((l, r))
        k = rng.choice([1, 2, 3, 5, 7, 11, 13, 97, 1000003])
        cases.append((values, updates, queries, k))
    return cases
