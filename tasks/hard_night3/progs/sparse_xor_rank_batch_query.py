SPEC = '''
sparse_xor_rank_batch_query(n, sparse, queries)

n is the coordinate bound: valid coordinates are integers in [0, n).
sparse is a sorted list of distinct integers in [0, n).
queries is a list of (l, r, t), where 0 <= l <= r < n and 0 <= t < n.

For each query, compute the XOR-rank of threshold t inside [l, r]:
the number of elements s in sparse with l <= s <= r and (s & t) == 0
(equivalently, s and t have disjoint set bits).

Return a list of integers, one count per query, in query order.

Input size limits: n up to 1,048,576, |sparse| up to 200,000, and queries up to 20,000.
The solution must handle the largest sizes in about a second.

Worked example:
n = 16
sparse = [1, 2, 3, 4, 5, 6, 7, 8]
queries = [(0, 7, 3), (0, 7, 4), (0, 15, 7)]
return [1, 3, 1]
'''

ENTRY = "sparse_xor_rank_batch_query"

def brute(n, sparse, queries):
    answers = []
    for l, r, t in queries:
        count = 0
        for s in sparse:
            if l <= s <= r and (s & t) == 0:
                count += 1
        answers.append(count)
    return answers

def gen_small(rng):
    cases = [
        (0, [], []),
        (1, [], [(0, 0, 0)]),
        (1, [0], [(0, 0, 0)]),
        (2, [0], [(0, 1, 1)]),
        (2, [1], [(0, 1, 1)]),
        (2, [0, 1], [(0, 1, 1)]),
        (4, [0, 1, 2, 3], [(0, 3, 3)]),
        (4, [0, 1, 2, 3], [(0, 3, 0)]),
        (4, [0, 1, 2, 3], [(1, 2, 1)]),
        (8, [0, 4, 7], [(0, 7, 4)]),
        (8, [0, 4, 7], [(0, 7, 7)]),
        (8, [0, 4, 7], [(4, 4, 4)]),
        (8, [0, 4, 7], [(0, 7, 0)]),
        (16, list(range(16)), [(0, 15, 15)]),
        (16, list(range(16)), [(0, 15, 0)]),
        (16, list(range(16)), [(5, 9, 3)]),
        (16, list(range(16)), [(5, 9, 8)]),
        (16, list(range(16)), [(0, 15, 8)]),
        (16, list(range(16)), [(0, 15, 12)]),
        (16, list(range(16)), [(0, 15, 5)]),
        (16, list(range(16)), [(0, 15, 10)]),
        (16, list(range(16)), [(0, 15, 6)]),
        (16, list(range(16)), [(0, 15, 9)]),
        (16, list(range(16)), [(0, 15, 14)]),
        (16, list(range(16)), [(0, 15, 7)]),
    ]
    while len(cases) < 30:
        n = rng.randint(1, 16)
        size = rng.randint(0, n)
        sparse = sorted(rng.sample(range(n), size))
        queries = []
        for _ in range(rng.randint(1, 4)):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            t = rng.randint(0, n - 1)
            queries.append((l, r, t))
        cases.append((n, sparse, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 1 << 20
        sparse = sorted(rng.sample(range(n), 200000))
        queries = []
        for _ in range(20000):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            t = rng.randint(0, n - 1)
            queries.append((l, r, t))
        cases.append((n, sparse, queries))
    return cases
