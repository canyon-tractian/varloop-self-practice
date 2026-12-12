import random

SPEC = '''
offline_prefix_rank_under_xor_transform(a, m, perm, queries)

Compute prefix xors b_i = a_1 xor a_2 xor ... xor a_i for i = 1..n.
Apply an xor permutation on the input universe U = [0, 2^m - 1]:
    z_i = b_i xor perm[b_i].
For a query x in U, define
    rank(x) = 1 + |{ i : (z_i xor x) < x }|.
Return a list of rank(x) for each x in queries, in the same order.
Ranks are 1-based; duplicate z_i values count separately.

Limits: 0 <= m <= 20, n = len(a) <= 200000, q = len(queries) <= 200000,
perm is a permutation of U of length 2^m, and 0 <= a_i, x < 2^m.
The solution must handle the largest sizes in about one second.

Worked example:
    a = [1, 2, 3], m = 2, perm = [0, 2, 1, 3], queries = [1, 2]
    b = [1, 3, 0]
    z = [1 xor perm[1], 3 xor perm[3], 0 xor perm[0]] = [3, 0, 0]
    rank(1) = 1 + 0 = 1
    rank(2) = 1 + 1 = 2
    return [1, 2]
'''

ENTRY = "offline_prefix_rank_under_xor_transform"

def brute(a, m, perm, queries):
    U = 1 << m
    b = 0
    z = []
    for v in a:
        b ^= v
        z.append(b ^ perm[b])
    ans = []
    for x in queries:
        cnt = 0
        for y in z:
            if (y ^ x) < x:
                cnt += 1
        ans.append(cnt + 1)
    return ans

def gen_small(rng):
    tuples = [
        ([], 2, [0, 1, 2, 3], []),
        ([], 2, [0, 1, 2, 3], [0, 3]),
        ([0], 0, [0], [0]),
        ([7], 3, [0, 1, 2, 3, 4, 5, 6, 7], [7]),
        ([5], 3, [0, 1, 2, 3, 4, 5, 6, 7], [0]),
        ([1, 2, 3], 2, [0, 2, 1, 3], [1, 2]),
        ([1, 1, 1], 2, [0, 1, 2, 3], [0, 1, 2, 3]),
        ([3, 3, 3], 2, [0, 1, 2, 3], [0, 1, 2, 3]),
        ([0, 0, 0], 3, [0, 1, 2, 3, 4, 5, 6, 7], [0, 7]),
        ([4, 5, 6, 7], 3, [0, 1, 2, 3, 4, 5, 6, 7], [0, 7]),
        ([1, 2], 1, [0, 1], [0, 1]),
        ([1], 1, [1, 0], [0, 1]),
        ([2, 3], 2, [3, 2, 1, 0], [0, 1, 2, 3]),
        ([6, 5, 4, 3, 2, 1, 0], 3, [7, 6, 5, 4, 3, 2, 1, 0], [0, 7]),
    ]
    while len(tuples) < 25:
        m = rng.choice([0, 1, 2, 3])
        U = 1 << m
        perm = list(range(U))
        rng.shuffle(perm)
        n = rng.randint(0, 6)
        q = rng.randint(0, 6)
        a = [rng.randrange(U) for _ in range(n)]
        queries = [rng.randrange(U) for _ in range(q)]
        tuples.append((a, m, perm, queries))
    return tuples

def gen_large(rng):
    U = 1 << 20
    tuples = []
    for _ in range(3):
        perm = list(range(U))
        rng.shuffle(perm)
        a = [rng.randrange(U) for _ in range(200000)]
        queries = [rng.randrange(U) for _ in range(200000)]
        tuples.append((a, 20, perm, queries))
    return tuples
