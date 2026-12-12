SPEC = '''
offline_xor_prefix_median_batch(A, queries)

Compute the prefix XOR array P of A, where P[0] = 0 and
P[i] = A[0] ^ A[1] ^ ... ^ A[i-1] for 1 <= i <= len(A).
Thus P has length len(A) + 1.

For each query (l, r) in queries, 0 <= l <= r <= len(A), find the exact
median of the subarray P[l:r+1]. If the subarray has odd length, return the
middle value. If it has even length, return the average of the two middle
values.

Return a list containing one median per query, in the same order as queries.

Limits: len(A) <= 200000, len(queries) <= 200000, 0 <= A[i] < 2^20,
and 0 <= l <= r <= len(A). The solution must handle the largest sizes in
about one second.

Worked example:
A = [1, 2, 3]
P = [0, 1, 3, 0]
queries = [(0, 3), (1, 2)]
Medians: median([0, 1, 3, 0]) = 0.5, median([1, 3]) = 2.0
Return: [0.5, 2.0]
'''

ENTRY = "offline_xor_prefix_median_batch"


def brute(A, queries):
    P = [0]
    acc = 0
    for x in A:
        acc ^= x
        P.append(acc)
    out = []
    for l, r in queries:
        vals = P[l:r + 1]
        s = sorted(vals)
        m = len(s)
        if m % 2 == 1:
            out.append(s[m // 2])
        else:
            out.append((s[m // 2 - 1] + s[m // 2]) / 2)
    return out


def gen_small(rng):
    tuples = [
        ([], []),
        ([], [(0, 0)]),
        ([0], [(0, 1)]),
        ([5], [(0, 1)]),
        ([7], [(0, 0)]),
        ([1, 2, 3], [(0, 3), (1, 2)]),
        ([9, 9, 9], [(0, 3)]),
        ([0, 0, 0, 0], [(0, 4)]),
        ([15, 15, 15, 15, 15], [(0, 5)]),
        ([1, 2, 3, 4], [(0, 4)]),
        ([2, 4, 6, 8], [(0, 4)]),
        ([3, 1, 2], [(0, 3), (1, 2)]),
    ]
    while len(tuples) < 25:
        n = rng.randint(0, 6)
        A = [rng.randint(0, 15) for _ in range(n)]
        q = rng.randint(0, 5)
        queries = []
        for _ in range(q):
            l = rng.randint(0, n)
            r = rng.randint(l, n)
            queries.append((l, r))
        tuples.append((A, queries))
    return tuples


def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 200000
        A = [rng.randint(0, (1 << 20) - 1) for _ in range(n)]
        q = 200000
        queries = []
        for _ in range(q):
            l = rng.randint(0, n)
            r = rng.randint(l, n)
            queries.append((l, r))
        tuples.append((A, queries))
    return tuples
