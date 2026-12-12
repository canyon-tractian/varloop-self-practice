SPEC = '''kth_frequency_suffix_quantile_batch(a, queries)

Return a list of the same length as queries.

For each query tuple (i, k, items):
- Consider the suffix a[i:].
- Consider only elements whose value is in the set(items).
- Return the kth smallest value among those elements, counting multiplicity.
- If fewer than k such elements exist, return None for that query.

Rules:
- a is a list of n integers, 1 <= a[j] <= n.
- queries is a list of q tuples (i, k, items).
- 0 <= i < n.
- 1 <= k <= n - i + 1.
- items is a nonempty list of integers in [1, n], length at most 20.
- The total length of items across all queries is at most 400000.
- n <= 100000 and q <= 20000.
- The solution must handle the largest allowed sizes in about one second.

Worked example:
a = [3, 1, 2, 3, 1]
queries = [(0, 2, [1, 3]), (2, 1, [2, 3]), (4, 2, [1])]
Return [1, 2, None].
'''

ENTRY = "kth_frequency_suffix_quantile_batch"


def brute(a, queries):
    out = []
    for i, k, items in queries:
        wanted = set(items)
        vals = [a[j] for j in range(i, len(a)) if a[j] in wanted]
        vals.sort()
        if k <= len(vals):
            out.append(vals[k - 1])
        else:
            out.append(None)
    return out


def gen_small(rng):
    cases = [
        ([], []),
        ([5], [(0, 1, [5])]),
        ([2, 2, 2], [(0, 2, [2])]),
        ([1, 2, 3], [(0, 3, [1, 2, 3])]),
        ([1, 2, 3], [(1, 2, [1, 2, 3])]),
        ([4, 1, 4, 1], [(0, 2, [1, 4])]),
        ([7], [(0, 1, [8])]),
        ([9, 8, 7], [(2, 1, [7])]),
        ([5, 5, 1], [(0, 2, [5])]),
        ([3, 1, 2], [(0, 1, [2])]),
        ([1, 1, 2, 2, 3], [(0, 4, [1, 2])]),
        ([6, 3, 6, 3, 6], [(1, 2, [3, 6])]),
    ]
    while len(cases) < 25:
        n = rng.randint(0, 6)
        a = [rng.randint(1, 4) for _ in range(n)]
        q = 0 if n == 0 else rng.randint(0, 5)
        queries = []
        for _ in range(q):
            i = rng.randint(0, n - 1)
            k = rng.randint(1, n - i + 1)
            items = [rng.randint(1, 4) for _ in range(rng.randint(1, 3))]
            queries.append((i, k, items))
        cases.append((a, queries))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 100000
        a = [rng.randint(1, n) for _ in range(n)]
        q = 20000
        queries = []
        for _ in range(q):
            i = rng.randint(0, n - 1)
            k = rng.randint(1, n - i + 1)
            items = [rng.randint(1, n) for _ in range(rng.randint(1, 20))]
            queries.append((i, k, items))
        cases.append((a, queries))
    return cases
