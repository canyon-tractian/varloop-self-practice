SPEC = '''
segment_tree_beats_range_chmax_range_sum_query(a, queries)

Maintain a large integer array under range max-update operations and answer range sum/minimum queries.

Input:
- a: list of n integers, where 0 <= n <= 200000. Each value is in [-1000000000, 1000000000].
- queries: list of m tuples, where 0 <= m <= 200000. The tuples are applied in order. Each tuple is one of:
  - ('chmax', l, r, x): for every index i with 0 <= l <= i <= r < n, set a[i] = max(a[i], x). Indices are 0-based and inclusive. x is in [-1000000000, 1000000000].
  - ('sum', l, r): append sum(a[l:r + 1]) to the output.
  - ('min', l, r): append min(a[l:r + 1]) to the output.
For non-empty ranges, 0 <= l <= r < n. If n == 0, queries must be empty.

Return:
- A list of integers containing one value for each 'sum' or 'min' query, in the order those queries appear.

Rules:
- Do not modify the input list a; return only the answer list.
- The solution must handle n = 200000 and m = 200000 in about a second.
- All returned values are exact Python integers.

Worked example:
a = [3, 1, 4, 1, 5]
queries = [('chmax', 0, 2, 2), ('sum', 0, 4), ('min', 1, 3), ('chmax', 2, 4, 6), ('sum', 0, 4)]

After the first update, a = [3, 2, 4, 1, 5].
The sum query returns 15.
The minimum query on indices 1..3 returns min(2, 4, 1) = 1.
The second update makes a = [3, 2, 6, 6, 6].
The final sum query returns 23.

Output: [15, 1, 23]
'''

ENTRY = "segment_tree_beats_range_chmax_range_sum_query"

def brute(a, queries):
    arr = list(a)
    out = []
    for q in queries:
        if q[0] == 'chmax':
            _, l, r, x = q
            for i in range(l, r + 1):
                if arr[i] < x:
                    arr[i] = x
        elif q[0] == 'sum':
            _, l, r = q
            out.append(sum(arr[l:r + 1]))
        elif q[0] == 'min':
            _, l, r = q
            out.append(min(arr[l:r + 1]))
        else:
            raise ValueError('unknown query')
    return out

def gen_small(rng):
    cases = [
        ([], []),
        ([5], [('sum', 0, 0), ('min', 0, 0)]),
        ([-5], [('sum', 0, 0), ('min', 0, 0)]),
        ([7, 7, 7], [('sum', 0, 2), ('min', 0, 2)]),
        ([1, 2, 3], [('chmax', 0, 2, 10), ('sum', 0, 2), ('min', 0, 2)]),
        ([10, 1, 10], [('chmax', 0, 2, 5), ('sum', 0, 2), ('min', 0, 2)]),
        ([0, 0, 0, 0], [('chmax', 1, 2, 100), ('sum', 0, 3), ('min', 0, 3)]),
        ([-100, -50, -10], [('chmax', 0, 2, -20), ('sum', 0, 2), ('min', 0, 2)]),
        ([5, 5, 5, 5], [('chmax', 0, 3, 5), ('sum', 0, 3), ('min', 0, 3)]),
        ([1, 2, 3, 4, 5], [('sum', 1, 3), ('min', 1, 3)]),
        ([1, 2, 3, 4, 5], [('chmax', 1, 3, 100), ('sum', 0, 4), ('min', 0, 4)]),
        ([2, 2, 2], [('chmax', 0, 0, 1), ('sum', 0, 2), ('min', 0, 2)]),
        ([3, 1, 2], [('chmax', 0, 2, 2), ('sum', 0, 2), ('min', 0, 2)]),
        ([9, 8, 7, 6], [('min', 0, 3), ('sum', 0, 3)]),
        ([-1, -2, -3], [('chmax', 0, 2, -2), ('sum', 0, 2), ('min', 0, 2)]),
        ([4, 4, 4, 4, 4], [('chmax', 0, 4, 3), ('sum', 0, 4), ('min', 0, 4)]),
        ([1, 2, 3, 4], [('chmax', 2, 3, 2), ('sum', 0, 3), ('min', 0, 3)]),
        ([5, 1, 5, 1], [('chmax', 0, 3, 2), ('sum', 0, 3), ('min', 0, 3)]),
        ([0], [('chmax', 0, 0, 0), ('sum', 0, 0), ('min', 0, 0)]),
        ([2, 2, 2, 2], [('chmax', 0, 1, 2), ('chmax', 2, 3, 2), ('sum', 0, 3), ('min', 0, 3)]),
    ]

    for _ in range(18):
        n = rng.randint(1, 6)
        a = [rng.randint(-5, 5) for _ in range(n)]
        queries = []
        for _ in range(rng.randint(0, 8)):
            if rng.random() < 0.45:
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                x = rng.randint(-5, 5)
                queries.append(('chmax', l, r, x))
            else:
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                if rng.random() < 0.5:
                    queries.append(('sum', l, r))
                else:
                    queries.append(('min', l, r))
        cases.append((a, queries))

    return cases

def gen_large(rng):
    cases = []
    for case_idx in range(3):
        n = 200000
        if case_idx == 0:
            a = [rng.randint(-1000000000, 1000000000) for _ in range(n)]
            x_lo, x_hi = -1000000000, 1000000000
        elif case_idx == 1:
            a = [rng.randint(0, 100) for _ in range(n)]
            x_lo, x_hi = -50, 150
        else:
            a = [rng.randint(-100, 100) for _ in range(n)]
            x_lo, x_hi = -150, 150

        queries = []
        for _ in range(200000):
            if rng.random() < 0.55:
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                x = rng.randint(x_lo, x_hi)
                queries.append(('chmax', l, r, x))
            else:
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                if rng.random() < 0.5:
                    queries.append(('sum', l, r))
                else:
                    queries.append(('min', l, r))

        cases.append((a, queries))
    return cases
