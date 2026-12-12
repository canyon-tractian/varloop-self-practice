SPEC = '''
order_statistics_under_xor_cutoff(a, cutoffs, queries)

Given:
- a: list of n nonnegative integers, 0 <= a[i] < 2^B.
- cutoffs: list of m nonnegative integers, 0 <= cutoffs[j] < 2^B.
- queries: list of q tuples (j, k), where 0 <= j < m and k is a positive integer.

For each query (j, k), consider the multiset
    S_j = { a[i] : (a[i] XOR cutoffs[j]) < cutoffs[j] }.
Return a list of length q. For query (j, k), return the k-th smallest element of S_j, 1-based, or None if |S_j| < k.

Rules:
- XOR is bitwise xor.
- Return values are in query order.
- Duplicates are kept; multiset semantics apply.
- 1 <= n <= 30000, 1 <= m <= 3000, 1 <= q <= 3000, and B <= 18, so values are below 262144.
- All inputs are valid; k may exceed |S_j|.
- The solution must handle the largest sizes in about one second.

Worked example:
a = [1, 2, 3, 4]
cutoffs = [3]
queries = [(0, 1), (0, 2), (0, 5)]

For cutoff 3:
- a=1: 1 XOR 3 = 2 < 3, include 1
- a=2: 2 XOR 3 = 1 < 3, include 2
- a=3: 3 XOR 3 = 0 < 3, include 3
- a=4: 4 XOR 3 = 7, not < 3, exclude 4

S_0 = [1, 2, 3]. Thus the answers are [1, 2, None].
'''

ENTRY = "order_statistics_under_xor_cutoff"

def brute(a, cutoffs, queries):
    answers = []
    for j, k in queries:
        c = cutoffs[j]
        s = [x for x in a if ((x ^ c) < c)]
        s.sort()
        if k <= len(s):
            answers.append(s[k - 1])
        else:
            answers.append(None)
    return answers

def gen_small(rng):
    tuples = [
        ([], [0], [(0, 1)]),
        ([0], [0], [(0, 1)]),
        ([0], [1], [(0, 1)]),
        ([1], [1], [(0, 1)]),
        ([1, 1, 2], [1], [(0, 1), (0, 2), (0, 3)]),
        ([5, 5, 9], [3], [(0, 1), (0, 2), (0, 3), (0, 4)]),
        ([2 ** 18 - 1], [2 ** 18 - 1], [(0, 1)]),
        ([0, 2 ** 18 - 1], [2 ** 17], [(0, 1), (0, 2)]),
        ([3, 6, 9], [5, 7], [(0, 1), (1, 2)]),
        ([8, 4, 2, 1], [15], [(0, 1), (0, 2), (0, 3), (0, 4)]),
        ([10, 20, 30], [0, 1], [(0, 1), (1, 1)]),
        ([15, 14, 13], [8], [(0, 1), (0, 2), (0, 3)]),
        ([7, 7, 7], [7], [(0, 1), (0, 2), (0, 3), (0, 4)]),
    ]
    while len(tuples) < 30:
        n = rng.randint(0, 6)
        m = rng.randint(1, 3)
        q = rng.randint(1, 4)
        a = [rng.randint(0, 7) for _ in range(n)]
        cutoffs = [rng.randint(0, 7) for _ in range(m)]
        queries = [(rng.randrange(m), rng.randint(1, n + 2)) for _ in range(q)]
        tuples.append((a, cutoffs, queries))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 30000
        m = 3000
        q = 3000
        a = [rng.randrange(1 << 18) for _ in range(n)]
        cutoffs = [rng.randrange(1 << 18) for _ in range(m)]
        queries = [(rng.randrange(m), rng.randint(1, n + 1)) for _ in range(q)]
        tuples.append((a, cutoffs, queries))
    return tuples
