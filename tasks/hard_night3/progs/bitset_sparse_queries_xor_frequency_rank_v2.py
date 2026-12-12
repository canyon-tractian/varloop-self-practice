SPEC = '''
bitset_sparse_queries_xor_frequency_rank_v2

Signature:
    bitset_sparse_queries_xor_frequency_rank_v2(positions, values, queries)

Inputs:
    positions: list of n distinct integers in [0, 2^20), sorted ascending.
    values: list of n integers in [0, 999], same length as positions.
    queries: list of query tuples. Each query is one of:
        ("xor_rank", x, k)
        ("range_popcount", l, r)
        ("freq_rank", v)

Definitions:
    popcount(m) is the number of 1 bits in the binary representation of m.

Return value:
    A list of integers, one answer per query, in query order.

Rules:
    For ("xor_rank", x, k): compute popcount(p XOR x) for every position p in positions.
        Return the k-th smallest of those values, 1-based. If k < 1 or k > n, return -1.
    For ("range_popcount", l, r): return the sum of popcount(values[i]) over all i such that
        l <= positions[i] <= r.
    For ("freq_rank", v): return the number of values[i] strictly less than v.

Limits:
    n and len(queries) are at most 200000. positions are distinct in [0, 2^20).
    values are in [0, 999]. x is in [0, 2^20). k may be outside [1, n].
    The solution must handle the largest sizes in about one second.

Worked example:
    positions = [1, 2, 3]
    values = [5, 6, 7]
    queries = [("xor_rank", 1, 1), ("range_popcount", 1, 3), ("freq_rank", 6)]
    Returns [0, 7, 1].
    Reason: popcount(1^1)=0, popcount(2^1)=2, popcount(3^1)=1, so the 1st smallest is 0.
    popcount(5)+popcount(6)+popcount(7)=2+2+3=7. Only value 5 is strictly less than 6.
'''

ENTRY = "bitset_sparse_queries_xor_frequency_rank_v2"


def brute(positions, values, queries):
    pos = list(positions)
    vals = list(values)
    out = []
    for q in queries:
        t = q[0]
        if t == "xor_rank":
            x = q[1]
            k = q[2]
            keys = [bin(p ^ x).count("1") for p in pos]
            keys.sort()
            if k < 1 or k > len(keys):
                out.append(-1)
            else:
                out.append(keys[k - 1])
        elif t == "range_popcount":
            l = q[1]
            r = q[2]
            out.append(sum(bin(v).count("1") for p, v in zip(pos, vals) if l <= p <= r))
        elif t == "freq_rank":
            v = q[1]
            out.append(sum(1 for val in vals if val < v))
        else:
            raise ValueError("unknown query type")
    return out


def gen_small(rng):
    cases = [
        ([], [], []),
        ([5], [3], []),
        ([5], [3], [("freq_rank", 4)]),
        ([1, 2, 3], [5, 6, 7], [("xor_rank", 1, 1), ("range_popcount", 1, 3), ("freq_rank", 6)]),
        ([1, 2, 3], [5, 6, 7], [("xor_rank", 1, 2), ("xor_rank", 1, 3), ("xor_rank", 1, 4)]),
        ([0, 1], [0, 0], [("xor_rank", 0, 1), ("xor_rank", 0, 2)]),
        ([0, 1], [0, 0], [("xor_rank", 1, 1), ("xor_rank", 1, 2)]),
        ([3, 5, 6], [1, 2, 3], [("range_popcount", 4, 6)]),
        ([3, 5, 6], [1, 2, 3], [("range_popcount", 0, 10)]),
        ([3, 5, 6], [1, 2, 3], [("range_popcount", 4, 4)]),
        ([3, 5, 6], [1, 2, 3], [("freq_rank", 1), ("freq_rank", 2), ("freq_rank", 4)]),
        ([7], [9], [("xor_rank", 7, 1), ("xor_rank", 7, 2)]),
        ([0, 2, 4, 6], [0, 0, 0, 0], [("xor_rank", 6, 1), ("xor_rank", 6, 2), ("xor_rank", 6, 3), ("xor_rank", 6, 4)]),
        ([1, 3, 5, 7], [8, 9, 10, 11], [("range_popcount", 2, 6)]),
        ([10, 20, 30], [100, 200, 300], [("freq_rank", 150), ("freq_rank", 250), ("freq_rank", 301)]),
        ([0], [0], [("xor_rank", 0, 1), ("range_popcount", 0, 0), ("freq_rank", 1)]),
        ([0], [0], [("freq_rank", 0)]),
        ([0], [0], [("freq_rank", 1)]),
        ([2, 3, 5, 6], [4, 1, 4, 2], [("freq_rank", 4), ("freq_rank", 5)]),
        ([0, 8, 12], [7, 7, 7], [("xor_rank", 8, 1), ("xor_rank", 8, 2), ("xor_rank", 8, 3)]),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 6)
        positions = sorted(rng.sample(range(8), n))
        values = [rng.randint(0, 5) for _ in range(n)]
        queries = []
        for _ in range(rng.randint(0, 5)):
            t = rng.choice(["xor_rank", "range_popcount", "freq_rank"])
            if t == "xor_rank":
                x = rng.randint(0, 7)
                k = rng.randint(1, n + 1)
                queries.append((t, x, k))
            elif t == "range_popcount":
                l = rng.randint(-1, 8)
                r = rng.randint(-1, 8)
                if l > r:
                    l, r = r, l
                queries.append((t, l, r))
            else:
                v = rng.randint(-1, 6)
                queries.append((t, v))
        cases.append((positions, values, queries))
    return cases[:30]


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        positions = sorted(rng.sample(range(1 << 20), n))
        values = [rng.randint(0, 999) for _ in range(n)]
        queries = []
        for _ in range(200000):
            t = rng.choice(["xor_rank", "range_popcount", "freq_rank"])
            if t == "xor_rank":
                x = rng.randint(0, (1 << 20) - 1)
                k = rng.randint(1, n)
                queries.append((t, x, k))
            elif t == "range_popcount":
                l = rng.randint(0, (1 << 20) - 1)
                r = rng.randint(0, (1 << 20) - 1)
                if l > r:
                    l, r = r, l
                queries.append((t, l, r))
            else:
                v = rng.randint(0, 1000)
                queries.append((t, v))
        cases.append((positions, values, queries))
    return cases
