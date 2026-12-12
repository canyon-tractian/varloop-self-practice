SPEC = '''
suffix_array_xor_range_min_query

Define suffix_array_xor_range_min_query(a, queries).

Inputs:
- a is a list of n integers, 0 <= a[i] <= 255.
- queries is a list of q pairs [l, r], inclusive, where 0 <= l <= r < n.
- n and q are at most 50000.

Definitions:
- pref[0] = 0 and pref[i+1] = pref[i] XOR a[i] for 0 <= i < n.
- suffix array sa is the list of indices 0..n-1 sorted by the suffix a[i:] in lexicographic order.
- b[j] = pref[sa[j]] for 0 <= j < n.

Return value:
- A list of q integers. The k-th returned integer is min(b[j] for j in [l, r]) for the k-th query [l, r].

Rules:
- Queries are answered in the order given.
- The solution must handle n = q = 50000 in about one second.
- Arguments and return values are plain Python literals.

Worked example:
a = [3, 1, 2]
pref = [0, 3, 2, 0]
sa = [1, 2, 0]
b = [3, 2, 0]
queries = [[0, 2], [0, 1], [1, 1]]
return [0, 2, 2]
'''

ENTRY = "suffix_array_xor_range_min_query"

def brute(a, queries):
    n = len(a)
    pref = [0] * (n + 1)
    acc = 0
    for i, x in enumerate(a):
        acc ^= x
        pref[i + 1] = acc
    sa = sorted(range(n), key=lambda i: a[i:])
    b = [pref[i] for i in sa]
    ans = []
    for l, r in queries:
        ans.append(min(b[l:r + 1]))
    return ans

def gen_small(rng):
    cases = [
        ([], []),
        ([5], [(0, 0)]),
        ([1, 1, 1], [(0, 2), (0, 0), (2, 2)]),
        ([0, 255, 0, 255], [(0, 3), (0, 1), (1, 2)]),
        ([7, 3, 9, 1, 5], [(0, 4), (1, 3), (2, 2)]),
        ([2, 2, 2], [(0, 2)]),
    ]
    while len(cases) < 25:
        n = rng.randint(0, 6)
        a = [rng.randint(0, 7) for _ in range(n)]
        queries = []
        if n > 0:
            for _ in range(rng.randint(0, 4)):
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                queries.append((l, r))
        cases.append((a, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 50000
        a = [rng.randint(0, 255) for _ in range(n)]
        q = 50000
        queries = []
        for i in range(q):
            if i % 2 == 0:
                queries.append((0, n - 1))
            else:
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                queries.append((l, r))
        cases.append((a, queries))
    return cases
