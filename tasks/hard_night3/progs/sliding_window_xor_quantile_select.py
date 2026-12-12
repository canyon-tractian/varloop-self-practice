SPEC = '''
sliding_window_xor_quantile_select(a, queries)

Given a nonnegative integer array a of length n, define prefix XORs p_0, p_1, ..., p_n by p_0 = 0 and p_i = a_0 xor a_1 xor ... xor a_{i-1} for 1 <= i <= n.

Each query is a tuple (l, r, k) with 0 <= l <= r <= n and 1 <= k <= r - l + 1. The query asks for the kth smallest value among the multiset p_l, p_{l+1}, ..., p_r, using 1-based rank. Ties are counted with multiplicity.

Return a list with one answer per query, in the same order as queries. If queries is empty, return [].

Input limits: 0 <= n <= 120000, 0 <= len(queries) <= 60000, 0 <= a_i < 2^18, and every query is valid as above. The solution must handle the largest sizes in about a second.

Worked example:
a = [1, 2, 3]
p = [0, 1, 3, 0]
queries = [(0, 3, 1), (0, 3, 2), (0, 3, 3), (0, 3, 4), (1, 3, 2)]
answers = [0, 0, 1, 3, 1]
'''

ENTRY = "sliding_window_xor_quantile_select"

def brute(a, queries):
    p = [0]
    for x in a:
        p.append(p[-1] ^ x)
    answers = []
    for l, r, k in queries:
        values = sorted(p[l:r + 1])
        answers.append(values[k - 1])
    return answers

def gen_small(rng):
    cases = [
        ([], [(0, 0, 1)]),
        ([], []),
        ([5], [(0, 1, 1), (0, 1, 2)]),
        ([1, 1], [(0, 2, 1), (0, 2, 2), (0, 2, 3)]),
        ([0, 0, 0], [(0, 3, 1), (0, 3, 2), (0, 3, 3), (0, 3, 4)]),
        ([(1 << 18) - 1], [(0, 1, 1), (0, 1, 2)]),
        ([7, 8, 15], [(0, 3, 1), (0, 3, 2), (0, 3, 3), (0, 3, 4)]),
        ([1, 2, 4, 8], [(0, 4, 1), (0, 4, 2), (0, 4, 3), (0, 4, 4), (0, 4, 5)]),
        ([9, 9, 9], [(0, 3, 1), (0, 3, 2), (0, 3, 3), (0, 3, 4)]),
        ([0], [(0, 1, 1), (0, 1, 2)]),
    ]
    for _ in range(22):
        n = rng.randint(0, 5)
        a = [rng.randint(0, 15) for _ in range(n)]
        q = rng.randint(0, 4)
        queries = []
        for _ in range(q):
            l = rng.randint(0, n)
            r = rng.randint(l, n)
            k = rng.randint(1, r - l + 1)
            queries.append((l, r, k))
        cases.append((a, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 120000
        a = [rng.randint(0, (1 << 18) - 1) for _ in range(n)]
        q = 60000
        queries = []
        for _ in range(q):
            l = rng.randint(0, n)
            r = rng.randint(l, n)
            k = rng.randint(1, r - l + 1)
            queries.append((l, r, k))
        cases.append((a, queries))
    return cases
