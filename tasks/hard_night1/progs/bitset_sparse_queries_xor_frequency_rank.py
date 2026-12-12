SPEC = '''
bitset_sparse_queries_xor_frequency_rank(positions, queries)

positions is a list of distinct integers, 0 <= p < 2**20. queries is a list of query tuples.
Each query is one of:
  ("popcount_range", l, r, c): return the number of positions p with l <= p <= r and popcount(p) == c.
  ("cum_freq", l, r, c): return the number of positions p with l <= p <= r and popcount(p) <= c.
  ("next_xor", x): among positions p > x, find the smallest value d = p xor x. Return (p, d) for the smallest such p; if no such p exists, return (-1, -1). If several p gave the same d, choose the smaller p.

popcount(p) is the number of 1 bits in the binary representation of p.
The function returns a list with one answer per query, in query order. popcount_range and cum_freq answers are ints; next_xor answers are tuples of ints.

All inputs are valid: l <= r, 0 <= c <= 20, 0 <= x < 2**20, and positions are distinct.
Limits: len(positions) <= 40000, len(queries) <= 40000, and p < 2**20. A correct solution must handle the largest inputs in about a second.

Worked example:
positions = [1, 2, 3, 4]
queries = [("popcount_range", 0, 4, 1), ("cum_freq", 0, 4, 1), ("next_xor", 2)]
answers = [3, 3, (3, 1)]
because positions with popcount 1 are 1, 2, 4; positions with popcount <= 1 are also 1, 2, 4; and for x = 2, p = 3 gives p xor x = 1, while p = 4 gives 6.
'''

ENTRY = "bitset_sparse_queries_xor_frequency_rank"

def brute(positions, queries):
    pos = list(positions)
    answers = []
    for q in queries:
        kind = q[0]
        if kind == "popcount_range":
            _, l, r, c = q
            answers.append(sum(1 for p in pos if l <= p <= r and p.bit_count() == c))
        elif kind == "cum_freq":
            _, l, r, c = q
            answers.append(sum(1 for p in pos if l <= p <= r and p.bit_count() <= c))
        elif kind == "next_xor":
            _, x = q
            best_p = None
            best_d = None
            for p in pos:
                if p > x:
                    d = p ^ x
                    if best_d is None or d < best_d or (d == best_d and p < best_p):
                        best_d = d
                        best_p = p
            answers.append((best_p, best_d) if best_p is not None else (-1, -1))
        else:
            raise ValueError("unknown query")
    return answers

def gen_small(rng):
    tuples = [
        ([], []),
        ([], [("popcount_range", 0, 10, 0), ("cum_freq", 0, 10, 20), ("next_xor", 3)]),
        ([0], [("popcount_range", 0, 0, 0), ("cum_freq", 0, 0, 0), ("next_xor", 0)]),
        ([7], [("popcount_range", 0, 10, 3), ("cum_freq", 0, 10, 2), ("next_xor", 7)]),
        ([1, 2, 3, 4, 5], [("popcount_range", 0, 10, 1), ("cum_freq", 0, 10, 1), ("next_xor", 2)]),
        ([8, 9, 10, 12], [("popcount_range", 0, 20, 2), ("cum_freq", 0, 20, 2), ("next_xor", 5)]),
        ([1048575], [("popcount_range", 0, 1048575, 20), ("cum_freq", 0, 1048575, 20), ("next_xor", 1048574)]),
        ([0, 1048575], [("popcount_range", 0, 1048575, 20), ("cum_freq", 0, 1048575, 1), ("next_xor", 0)]),
        ([5, 6, 7], [("popcount_range", 0, 10, 2), ("cum_freq", 0, 10, 2), ("next_xor", 5)]),
        ([3, 6, 9, 12], [("popcount_range", 0, 20, 2), ("cum_freq", 0, 20, 1), ("next_xor", 1)]),
    ]
    for _ in range(24):
        n = rng.randint(0, 8)
        positions = sorted(rng.sample(range(0, 16), n))
        qn = rng.randint(0, 8)
        queries = []
        for _ in range(qn):
            kind = rng.choice(["popcount_range", "cum_freq", "next_xor"])
            if kind == "next_xor":
                queries.append(("next_xor", rng.randint(0, 15)))
            else:
                l = rng.randint(0, 15)
                r = rng.randint(l, 15)
                queries.append((kind, l, r, rng.randint(0, 4)))
        tuples.append((positions, queries))
    return tuples

def gen_large(rng):
    tuples = []
    limit = (1 << 20) - 1
    for _ in range(3):
        positions = sorted(rng.sample(range(0, 1 << 20), 40000))
        queries = []
        for _ in range(40000):
            kind = rng.choice(["popcount_range", "cum_freq", "next_xor"])
            if kind == "next_xor":
                queries.append(("next_xor", rng.randint(0, limit)))
            else:
                l = rng.randint(0, limit)
                r = rng.randint(l, limit)
                queries.append((kind, l, r, rng.randint(0, 20)))
        tuples.append((positions, queries))
    return tuples
