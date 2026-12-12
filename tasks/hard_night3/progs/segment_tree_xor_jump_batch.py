import random

SPEC = '''
segment_tree_xor_jump_batch(a, queries)

Given an integer array a of length n, define the xor prefix array p by
p[i] = a[0] ^ a[1] ^ ... ^ a[i] for 0 <= i < n.

Each query is a tuple (l, r, t) with 0 <= l <= r < n and integer t.
For each query, return the smallest index i in [l, r] such that p[i] == t,
or -1 if no such index exists.

Return a list of integers, one per query, in the same order as queries.

Limits: 0 <= n <= 150000, 0 <= len(queries) <= 150000, and all array
values and query targets are integers in [0, 2**31 - 1]. The solution must
handle the largest sizes in about one second.

Worked example:
a = [1, 2, 3]
p = [1, 3, 0]
queries = [(0, 2, 0), (0, 2, 1), (1, 2, 7)]
return [2, 0, -1]
'''

ENTRY = "segment_tree_xor_jump_batch"


def brute(a, queries):
    p = []
    acc = 0
    for x in a:
        acc ^= x
        p.append(acc)
    out = []
    for l, r, t in queries:
        found = -1
        for i in range(l, r + 1):
            if p[i] == t:
                found = i
                break
        out.append(found)
    return out


def gen_small(rng):
    tuples = []
    tuples.append(([], []))
    tuples.append(([5], [(0, 0, 5)]))
    tuples.append(([5], [(0, 0, 6)]))
    tuples.append(([1, 2, 3], [(0, 2, 0), (0, 2, 1), (1, 2, 7)]))
    tuples.append(([7, 7, 7], [(0, 2, 7), (0, 2, 0)]))
    tuples.append(([0, 0, 0], [(0, 2, 0)]))
    tuples.append(([1, 1, 1, 1], [(0, 3, 0), (0, 3, 1)]))
    tuples.append(([5, 5, 5, 5], [(0, 3, 5), (0, 3, 0)]))
    tuples.append(([3, 6, 5], [(0, 2, 0), (0, 2, 3), (1, 2, 5)]))
    tuples.append(([9, 9, 9, 9, 9], [(0, 4, 9), (0, 4, 0)]))
    tuples.append(([2, 4, 6, 8], [(0, 3, 0), (2, 3, 14)]))
    for _ in range(22):
        n = rng.randint(0, 9)
        a = [rng.randint(0, 7) for _ in range(n)]
        q = rng.randint(0, 9) if n else 0
        queries = []
        for _ in range(q):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            t = rng.randint(0, 7)
            queries.append((l, r, t))
        tuples.append((a, queries))
    return tuples


def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 150000
        a = [rng.randint(0, 2**31 - 1) for _ in range(n)]
        q = 150000
        queries = []
        for _ in range(q):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            t = rng.randint(0, 2**31 - 1)
            queries.append((l, r, t))
        tuples.append((a, queries))
    return tuples
