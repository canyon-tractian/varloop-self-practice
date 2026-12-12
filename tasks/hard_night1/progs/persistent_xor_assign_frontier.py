import random

SPEC = '''
persistent_xor_assign_frontier(A, updates, queries)

A is a list of n integers, each 0 or 1. updates is a list of k tuples (l, r), where 0 <= l <= r < n and indices are 0-based inclusive. Version 0 is A. Version j (1-based) is obtained from version j-1 by flipping every bit in A_{j-1}[l:r+1], i.e. replacing each value x by x XOR 1.

queries is a list of q tuples (v, p, t), where 0 <= v <= k, 1 <= p <= n, and t is 0 or 1. For query (v, p, t), let B be the first p entries of version v. Count indices i in [0, p) that are prefix minima under the toggled comparator:
- t = 0: i is a prefix minimum iff B[i] <= B[j] for every j < i.
- t = 1: i is a prefix minimum iff B[i] >= B[j] for every j < i.

Return a list of q integers, one answer per query, in query order.

Limits: 1 <= n <= 200000, 0 <= k <= 200000, 0 <= q <= 200000. The solution must handle the largest sizes in about a second.

Worked example:
A = [1, 0, 1]
updates = [(0, 1)]
queries = [(0, 3, 0), (1, 3, 0), (1, 3, 1)]
Version 0 is [1, 0, 1]. Version 1 flips indices 0 and 1, giving [0, 1, 1].
Answers: query (0, 3, 0) counts zeros in [1, 0, 1], answer 1.
Query (1, 3, 0) counts zeros in [0, 1, 1], answer 1.
Query (1, 3, 1) counts ones in [0, 1, 1], answer 2.
Return [1, 1, 2].
'''

ENTRY = "persistent_xor_assign_frontier"

def brute(A, updates, queries):
    answers = []
    for item in queries:
        v, p, t = item
        B = list(A)
        for j in range(v):
            l, r = updates[j]
            for i in range(l, r + 1):
                B[i] ^= 1
        B = B[:p]
        count = 0
        for i in range(p):
            ok = True
            for j in range(i):
                if t == 0:
                    if not (B[i] <= B[j]):
                        ok = False
                        break
                else:
                    if not (B[i] >= B[j]):
                        ok = False
                        break
            if ok:
                count += 1
        answers.append(count)
    return answers

def gen_small(rng):
    fixed = [
        ([0], [], [(0, 1, 0)]),
        ([1], [], [(0, 1, 0)]),
        ([1], [], [(0, 1, 1)]),
        ([0, 0], [], [(0, 2, 0), (0, 2, 1)]),
        ([1, 1], [], [(0, 2, 0), (0, 2, 1)]),
        ([0, 1, 0], [], [(0, 3, 0), (0, 3, 1)]),
        ([1, 0, 1], [], [(0, 3, 0), (0, 3, 1)]),
        ([0, 1], [(0, 1)], [(1, 2, 0), (1, 2, 1)]),
        ([1, 0], [(0, 1)], [(1, 2, 0), (1, 2, 1)]),
        ([0, 1, 1, 0], [(0, 3)], [(1, 4, 0), (1, 4, 1)]),
        ([1, 1, 1, 1], [(0, 3)], [(1, 4, 0), (1, 4, 1)]),
        ([0, 1, 0, 1], [(0, 1), (2, 3)], [(2, 4, 0), (2, 4, 1)]),
        ([1, 0, 1, 0], [(0, 1), (2, 3)], [(2, 4, 0), (2, 4, 1)]),
        ([0, 0, 1, 1], [(1, 2)], [(1, 4, 0), (1, 4, 1)]),
        ([1, 1, 0, 0], [(1, 2)], [(1, 4, 0), (1, 4, 1)]),
        ([0, 1, 0, 1, 0], [(0, 4)], [(1, 5, 0), (1, 5, 1)]),
        ([1, 0, 1, 0, 1], [(0, 4)], [(1, 5, 0), (1, 5, 1)]),
        ([0, 1, 1, 0, 1], [(1, 3)], [(1, 5, 0), (1, 5, 1)]),
        ([1, 0, 0, 1, 0], [(1, 3)], [(1, 5, 0), (1, 5, 1)]),
        ([0, 1, 0, 1, 1, 0], [(0, 5)], [(1, 6, 0), (1, 6, 1)]),
        ([1, 0, 1, 0, 0, 1], [(0, 5)], [(1, 6, 0), (1, 6, 1)]),
        ([0, 1, 0, 1, 0, 1], [(0, 2), (3, 5)], [(2, 6, 0), (2, 6, 1)]),
        ([1, 0, 1, 0, 1, 0], [(0, 2), (3, 5)], [(2, 6, 0), (2, 6, 1)]),
        ([0, 0, 0, 0, 0, 0], [(0, 5), (0, 5)], [(2, 6, 0), (2, 6, 1)]),
        ([1, 1, 1, 1, 1, 1], [(0, 5), (0, 5)], [(2, 6, 0), (2, 6, 1)]),
        ([0, 1], [], []),
        ([1], [], []),
        ([0, 1, 1], [(0, 2)], []),
        ([1, 0], [], [(0, 1, 0)]),
        ([0, 1], [(0, 0)], [(1, 1, 0)]),
    ]
    cases = list(fixed)
    for _ in range(20):
        n = rng.randint(1, 6)
        k = rng.randint(0, 3)
        q = rng.randint(0, 4)
        A = [rng.randint(0, 1) for _ in range(n)]
        updates = []
        for _ in range(k):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            updates.append((l, r))
        queries = []
        for _ in range(q):
            v = rng.randint(0, k)
            p = rng.randint(1, n)
            t = rng.randint(0, 1)
            queries.append((v, p, t))
        cases.append((A, updates, queries))
    return cases

def gen_large(rng):
    n = 200000
    k = 200000
    q = 200000
    cases = []
    for _ in range(3):
        A = [rng.randint(0, 1) for _ in range(n)]
        updates = []
        for _ in range(k):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            updates.append((l, r))
        queries = []
        for _ in range(q):
            v = rng.randint(0, k)
            p = rng.randint(1, n)
            t = rng.randint(0, 1)
            queries.append((v, p, t))
        cases.append((A, updates, queries))
    return cases
