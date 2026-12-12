import random

SPEC = '''
offline_xor_spectrum_cutoff_count(a, queries)

Given an integer array a of length n and m queries, where each query is a tuple (l, r, v), count unordered pairs i < j with l <= i < j <= r (1-based inclusive bounds) such that (a[i] XOR a[j]) <= v. Return a list of m integers, one per query, in the same order as queries.

Rules:
- a contains n integers, 0 <= n <= 4000.
- Every value a[i] is an integer with 0 <= a[i] <= 1023.
- Every query has 1 <= l <= r <= n and 0 <= v <= 1023.
- The number of queries m satisfies 0 <= m <= 4000.
- Return exactly a list of m Python integers.
- The solution must handle the largest allowed inputs in about a second.

Worked example:
a = [1, 2, 3]
queries = [(1, 3, 2), (1, 2, 1), (2, 3, 3)]
Pair XORs inside [1, 3] are: a[1]^a[2] = 3, a[1]^a[3] = 2, a[2]^a[3] = 1.
For (1, 3, 2): pairs with XOR <= 2 are (1, 3) and (2, 3), so the answer is 2.
For (1, 2, 1): the only pair has XOR 3 > 1, so the answer is 0.
For (2, 3, 3): the only pair has XOR 1 <= 3, so the answer is 1.
Return [2, 0, 1].
'''

ENTRY = "offline_xor_spectrum_cutoff_count"

def brute(a, queries):
    n = len(a)
    answers = []
    for query in queries:
        l, r, v = query
        lo = l - 1
        hi = r - 1
        count = 0
        for i in range(lo, hi):
            ai = a[i]
            for j in range(i + 1, hi + 1):
                if (ai ^ a[j]) <= v:
                    count += 1
        answers.append(count)
    return answers

def gen_small(rng):
    cases = [
        ([], []),
        ([5], []),
        ([5], [(1, 1, 0)]),
        ([5], [(1, 1, 1023)]),
        ([0, 0], [(1, 2, 0)]),
        ([0, 1], [(1, 2, 1)]),
        ([0, 1], [(1, 2, 0)]),
        ([1, 2, 3], [(1, 3, 2)]),
        ([1, 2, 3], [(1, 3, 3)]),
        ([7, 7, 7], [(1, 3, 0)]),
        ([5, 9, 3], [(1, 3, 7)]),
        ([1023, 1023], [(1, 2, 1023)]),
        ([1023, 0], [(1, 2, 1023)]),
        ([1023, 0], [(1, 2, 1022)]),
        ([4, 4, 4, 4], [(1, 4, 0)]),
        ([1, 2, 3, 4], [(1, 4, 1)]),
        ([2, 3, 1], [(1, 3, 2)]),
        ([8, 8, 9], [(1, 3, 1)]),
        ([3, 1, 4, 1, 5], [(1, 5, 4), (2, 4, 2)]),
        ([6, 6, 6, 1], [(1, 4, 0), (1, 4, 7)]),
        ([9, 2, 9, 2], [(1, 4, 9), (1, 4, 7)]),
        ([0, 2, 4, 6], [(1, 4, 6), (1, 4, 5)]),
        ([1, 3, 5, 7], [(1, 4, 6), (1, 4, 7)]),
        ([10, 20, 30], [(1, 3, 40), (1, 2, 10)]),
        ([15, 15, 8, 8], [(1, 4, 7), (1, 4, 8)]),
    ]
    for _ in range(12):
        n = rng.randint(0, 5)
        a = [rng.randint(0, 7) for _ in range(n)]
        m = rng.randint(0, 4) if n > 0 else 0
        queries = []
        for _ in range(m):
            l = rng.randint(1, n)
            r = rng.randint(l, n)
            v = rng.randint(0, 7)
            queries.append((l, r, v))
        cases.append((a, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 4000
        m = 4000
        a = [rng.randint(0, 1023) for _ in range(n)]
        queries = []
        for _ in range(m):
            l = rng.randint(1, n)
            r = rng.randint(l, n)
            v = rng.randint(0, 1023)
            queries.append((l, r, v))
        cases.append((a, queries))
    return cases
