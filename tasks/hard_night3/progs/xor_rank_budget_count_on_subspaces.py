SPEC = '''
xor_rank_budget_count_on_subspaces(vectors, queries)

vectors: list of m nonnegative integers, each < 2^n, where n is the maximum bit_length of vectors (or 1 if vectors is empty). Interpret each integer as a vector over GF(2)^n, with bit i as coordinate i.
queries: list of (mask, budget). mask is an m-bit integer, 0 <= mask < 2^m. budget is an integer with 0 <= budget <= 3.
For each query, consider every submask s of mask, i.e. s & ~mask == 0. Let V(s) be the list of vectors[i] for i in [0, m) such that bit i of s is set. Define xor_rank(V) as the dimension over GF(2) of the span of V; xor_rank([]) = 0.
Return a list of integers, one per query, giving the number of submasks s of mask whose xor_rank(V(s)) <= budget.

Limits: m <= 40, n <= 24, len(queries) <= 6, 0 <= budget <= 3. The largest inputs must be solved in about a second.
Worked example: vectors=[1, 2, 3], queries=[(7, 1), (7, 2)]. The submasks of 7 have ranks: 0 -> 0, 1 -> 1, 2 -> 1, 3 -> 2, 4 -> 1, 5 -> 2, 6 -> 2, 7 -> 2. Thus the counts are 4 for budget 1 and 8 for budget 2, so the return value is [4, 8].
'''

ENTRY = "xor_rank_budget_count_on_subspaces"

def brute(vectors, queries):
    def rank(vecs):
        n = max([v.bit_length() for v in vecs] + [0])
        basis = [0] * n
        r = 0
        for v in vecs:
            x = v
            while x:
                i = x.bit_length() - 1
                if basis[i]:
                    x ^= basis[i]
                else:
                    basis[i] = x
                    r += 1
                    break
        return r

    def submasks(mask):
        s = mask
        while True:
            yield s
            if s == 0:
                break
            s = (s - 1) & mask

    out = []
    for mask, budget in queries:
        count = 0
        for s in submasks(mask):
            vecs = [vectors[i] for i in range(len(vectors)) if (s >> i) & 1]
            if rank(vecs) <= budget:
                count += 1
        out.append(count)
    return out

def gen_small(rng):
    tuples = [
        ([], [(0, 0)]),
        ([0], [(1, 0)]),
        ([0], [(1, 1)]),
        ([1], [(1, 0)]),
        ([1], [(1, 1)]),
        ([1, 2], [(3, 1)]),
        ([1, 2], [(3, 2)]),
        ([3, 3], [(3, 1)]),
        ([1, 2, 3], [(7, 1)]),
        ([1, 2, 3], [(7, 2)]),
        ([1, 2, 3], [(7, 3)]),
        ([5, 6, 3], [(7, 1)]),
        ([5, 6, 3], [(7, 2)]),
        ([1, 2, 3, 4], [(15, 2)]),
        ([1, 2, 3, 4], [(15, 3)]),
        ([7, 7, 7], [(7, 1)]),
        ([7, 7, 7], [(7, 2)]),
        ([1, 2, 4, 8], [(15, 2)]),
        ([1, 2, 4, 8], [(15, 3)]),
        ([3, 5, 6], [(7, 2), (7, 1)]),
        ([3, 5, 6], [(5, 1), (6, 1)]),
        ([9, 10, 11], [(7, 3)]),
    ]
    for _ in range(14):
        m = rng.randint(0, 4)
        n = rng.randint(1, 3)
        vecs = [rng.randint(0, (1 << n) - 1) for _ in range(m)]
        mask = rng.randint(0, (1 << m) - 1) if m > 0 else 0
        queries = [(mask, rng.randint(0, 3))]
        if rng.random() < 0.5:
            queries.append((mask, rng.randint(0, 3)))
        tuples.append((vecs, queries))
    return tuples

def gen_large(rng):
    out = []
    for _ in range(3):
        m = 40
        n = 24
        vecs = [rng.randint(0, (1 << n) - 1) for _ in range(m)]
        mask = (1 << m) - 1
        queries = [(mask, 3), (mask, 2), (mask, 1)]
        out.append((vecs, queries))
    return out
