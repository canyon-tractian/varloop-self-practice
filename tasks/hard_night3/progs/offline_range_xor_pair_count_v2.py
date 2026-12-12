SPEC = '''
offline_range_xor_pair_count_v2(a, queries)

Given a list a of n integers and a list queries of q tuples (l, r, x), answer each query independently.

For query (l, r, x), count ordered pairs (i, j) such that:
- l <= i <= r,
- l <= j <= r,
- a[i] XOR a[j] == x.

Indices are 0-based and inclusive. The two indices may be equal; in particular, when x == 0, pairs (i, i) count.

Return a list of q integers, in the same order as queries.

Limits:
- 0 <= n <= 20000
- 0 <= q <= 20000
- 0 <= a[i] < 2^20
- 0 <= l <= r < n
- 0 <= x < 2^20
- The solution must handle the largest sizes in about a second.

Example:
a = [1, 2, 3]
queries = [(0, 2, 1), (0, 2, 0)]
return [2, 3]
'''

ENTRY = "offline_range_xor_pair_count_v2"

def brute(a, queries):
    answers = []
    n = len(a)
    for l, r, x in queries:
        cnt = 0
        for i in range(l, r + 1):
            ai = a[i]
            for j in range(l, r + 1):
                if (ai ^ a[j]) == x:
                    cnt += 1
        answers.append(cnt)
    return answers

def gen_small(rng):
    cases = [
        ([], []),
        ([7], [(0, 0, 0)]),
        ([7], [(0, 0, 7)]),
        ([7], [(0, 0, 1)]),
        ([0, 0], [(0, 1, 0)]),
        ([0, 0], [(0, 1, 1)]),
        ([3, 3, 1], [(0, 2, 0)]),
        ([3, 3, 1], [(0, 2, 3)]),
        ([1, 2, 3], [(0, 2, 1), (0, 2, 0)]),
        ([5, 5, 5], [(0, 2, 0)]),
        ([5, 5, 5], [(0, 2, 5)]),
        ([1, 1, 2], [(0, 2, 3)]),
    ]
    while len(cases) < 25:
        n = rng.randint(0, 5)
        a = [rng.randint(0, 7) for _ in range(n)]
        q = rng.randint(0, 4)
        queries = []
        for _ in range(q):
            if n == 0:
                break
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            x = rng.randint(0, 7)
            queries.append((l, r, x))
        cases.append((a, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 20000
        a = [rng.randint(0, (1 << 20) - 1) for _ in range(n)]
        q = 20000
        queries = []
        for _ in range(q):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            x = rng.randint(0, (1 << 20) - 1)
            queries.append((l, r, x))
        cases.append((a, queries))
    return cases
