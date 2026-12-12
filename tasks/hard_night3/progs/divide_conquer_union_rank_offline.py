SPEC = '''
divide_conquer_union_rank_offline(a, queries)

You are given an array `a` of `n` integers and a list `queries` of `m` range pairs.

Each query is a tuple `(l1, r1, l2, r2)`, where all indices are inclusive and 0-based. The ranges are nonempty: `0 <= l1 <= r1 < n` and `0 <= l2 <= r2 < n`.

For each query, compute the size of the union of the two sets of values:

    size = len(set(a[l1:r1 + 1]) | set(a[l2:r2 + 1]))

Return a list of `m` integers, one answer per query, in the same order as `queries`.

Rules:
- Indices are inclusive and 0-based.
- Duplicate values inside a range count once.
- The union ignores multiplicity.
- The answer for a query depends only on the values in the two ranges.
- Do not print anything; return only the list of integers.

Input size limits:
- `0 <= n <= 20000`
- `0 <= m <= 20000`
- values are integers in `[0, 10**9]`
- The solution must handle the largest allowed sizes in about a second.

Worked example:
    a = [1, 2, 2, 3]
    queries = [(0, 3, 0, 1), (1, 2, 2, 3)]
    returns [3, 2]

    For (0, 3, 0, 1): first range values are {1, 2, 3}, second are {1, 2}; union size is 3.
    For (1, 2, 2, 3): first range values are {2}, second are {2, 3}; union size is 2.
'''

ENTRY = "divide_conquer_union_rank_offline"

def brute(a, queries):
    answers = []
    for query in queries:
        l1, r1, l2, r2 = query
        first = set(a[l1:r1 + 1])
        second = set(a[l2:r2 + 1])
        answers.append(len(first | second))
    return answers

def gen_small(rng):
    cases = [
        ([], []),
        ([5], [(0, 0, 0, 0)]),
        ([5], [(0, 0, 0, 0), (0, 0, 0, 0)]),
        ([1, 1, 1], [(0, 2, 0, 2)]),
        ([1, 2, 2, 3], [(0, 3, 0, 1), (1, 2, 2, 3)]),
        ([0, 10 ** 9, 0], [(0, 2, 0, 2)]),
        ([3, 3, 3, 3], [(0, 1, 2, 3)]),
        ([9, 8, 7, 6], [(0, 3, 0, 3)]),
        ([4, 4, 5, 5], [(0, 1, 2, 3), (0, 3, 0, 3)]),
        ([2, 2, 2, 1], [(0, 2, 3, 3)]),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 6)
        a = [rng.randint(0, 3) for _ in range(n)]
        if n == 0:
            queries = []
        else:
            m = rng.randint(0, 4)
            queries = []
            for _ in range(m):
                i = rng.randint(0, n - 1)
                j = rng.randint(0, n - 1)
                k = rng.randint(0, n - 1)
                l = rng.randint(0, n - 1)
                l1, r1 = (i, j) if i <= j else (j, i)
                l2, r2 = (k, l) if k <= l else (l, k)
                queries.append((l1, r1, l2, r2))
        cases.append((a, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 20000
        m = 20000
        a = [rng.randint(0, 1000) for _ in range(n)]
        queries = []
        for _ in range(m):
            i = rng.randint(0, n - 1)
            j = rng.randint(0, n - 1)
            k = rng.randint(0, n - 1)
            l = rng.randint(0, n - 1)
            l1, r1 = (i, j) if i <= j else (j, i)
            l2, r2 = (k, l) if k <= l else (l, k)
            queries.append((l1, r1, l2, r2))
        cases.append((a, queries))
    return cases
