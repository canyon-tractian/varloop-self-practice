SPEC = '''
offline_xor_prefix_order_statistic_batch(a, queries)

Given n 64-bit integers a[0..n-1], define prefix XORs p_i = a[0] xor a[1] xor ... xor a[i-1] for i in [0..n], with p_0 = 0.

For each query (l, r, k), consider the multiset { p_i : i in [l..r] } and return the kth smallest value in that multiset, counting ties with multiplicity.

Return a list of integers, one per query, in the same order as queries.

Rules:
- a is a list of n Python integers, each in [0, 2^64 - 1].
- queries is a list of (l, r, k) tuples.
- 0 <= n <= 200000.
- 0 <= len(queries) <= 200000.
- 0 <= l <= r <= n.
- 1 <= k <= r - l + 1.
- The solution must handle the largest sizes in about one second.

Worked example:
a = [1, 2, 3]
p = [0, 1, 3, 0]
queries = [(1, 3, 1), (0, 3, 2), (2, 2, 1)]
returns [0, 0, 3]
'''

ENTRY = "offline_xor_prefix_order_statistic_batch"

def brute(a, queries):
    n = len(a)
    pref = [0] * (n + 1)
    for i in range(1, n + 1):
        pref[i] = pref[i - 1] ^ a[i - 1]
    out = []
    for q in queries:
        l, r, k = q
        vals = [pref[i] for i in range(l, r + 1)]
        vals.sort()
        out.append(vals[k - 1])
    return out

def gen_small(rng):
    cases = [
        ([], [(0, 0, 1)]),
        ([5], [(0, 1, 1), (0, 1, 2)]),
        ([0, 0, 0], [(0, 3, 2)]),
        ([1, 2, 3], [(1, 3, 1), (0, 3, 2), (2, 2, 1)]),
        ([7, 7, 7], [(0, 3, 3)]),
        ([2 ** 64 - 1, 2 ** 64 - 1], [(0, 2, 2)]),
        ([10, 20, 30, 40], [(1, 4, 2), (0, 0, 1)]),
        ([123, 456, 789, 0, 1], [(2, 4, 2), (0, 5, 5)]),
    ]
    for _ in range(20):
        n = rng.randint(0, 5)
        a = [rng.randint(0, 15) for _ in range(n)]
        m = rng.randint(1, 4)
        queries = []
        for _ in range(m):
            l = rng.randint(0, n)
            r = rng.randint(l, n)
            k = rng.randint(1, r - l + 1)
            queries.append((l, r, k))
        cases.append((a, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        a = [rng.getrandbits(64) for _ in range(n)]
        queries = []
        for _ in range(200000):
            l = rng.randint(0, n)
            r = rng.randint(l, n)
            k = rng.randint(1, r - l + 1)
            queries.append((l, r, k))
        cases.append((a, queries))
    return cases
