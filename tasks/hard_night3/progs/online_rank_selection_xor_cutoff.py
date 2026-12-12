SPEC = '''
online_rank_selection_xor_cutoff(stream, queries)

You are given an online stream of nonnegative integers and a list of queries.
The stream elements are inserted into a set; duplicate stream values are ignored.
Initially the xor reference is 0.

Queries are tuples:
- ("set_ref", r): set the current xor reference to r. This produces no output.
- ("rank", v): output the number of inserted x such that (x XOR r) <= v, where r is the current reference.
- ("select", k): output the kth smallest value in {x XOR r : x in the current set}, using 1-based indexing. If k is not between 1 and the current set size, output -1.

Return a list of integers containing the outputs of rank and select queries, in query order.

Input limits: stream length up to 20000, queries length up to 20000, integers are between 0 and 131071 inclusive, and k is between 1 and 20000. A correct solution must handle the largest inputs in about one second.

Worked example:
stream = [1, 2, 3]
queries = [("set_ref", 1), ("rank", 2), ("select", 2), ("select", 4)]
The set is {1, 2, 3}; after setting r = 1 the xor values are {0, 3, 2}, sorted as [0, 2, 3].
rank(2) counts values <= 2, so it outputs 2.
select(2) outputs 2.
select(4) is invalid, so it outputs -1.
Return [2, 2, -1].
'''

ENTRY = "online_rank_selection_xor_cutoff"

def brute(stream, queries):
    S = set()
    ref = 0
    out = []
    for x in stream:
        S.add(x)
    for q in queries:
        op = q[0]
        if op == "set_ref":
            ref = q[1]
        elif op == "rank":
            v = q[1]
            out.append(sum(1 for x in S if (x ^ ref) <= v))
        elif op == "select":
            k = q[1]
            vals = sorted(x ^ ref for x in S)
            if 1 <= k <= len(vals):
                out.append(vals[k - 1])
            else:
                out.append(-1)
        else:
            raise ValueError("unknown query")
    return out

def gen_small(rng):
    return [
        ([], []),
        ([], [("rank", 10), ("select", 1)]),
        ([7], [("select", 1), ("rank", 7)]),
        ([7], [("set_ref", 9), ("select", 1), ("rank", 0)]),
        ([1, 1, 2], [("select", 1), ("select", 2), ("rank", 10)]),
        ([0], [("set_ref", 0), ("rank", 0), ("select", 1)]),
        ([0], [("set_ref", 131071), ("select", 1), ("rank", 131071)]),
        ([3, 5, 9], [("set_ref", 5), ("rank", 7), ("select", 2)]),
        ([1, 2, 4, 8], [("set_ref", 3), ("rank", 7), ("select", 3)]),
        ([10, 20, 30], [("set_ref", 15), ("rank", 100), ("select", 3)]),
        ([5, 5, 6], [("set_ref", 6), ("rank", 6), ("select", 2)]),
        ([2, 3], [("set_ref", 1), ("rank", 0), ("select", 2)]),
        ([9], [("set_ref", 9), ("rank", 0), ("select", 1)]),
        ([4, 8, 16], [("set_ref", 12), ("rank", 20), ("select", 2)]),
        ([1, 2, 3, 4], [("set_ref", 6), ("rank", 15), ("select", 4)]),
        ([8, 4, 2], [("set_ref", 7), ("rank", 15), ("select", 1)]),
        ([6, 7], [("set_ref", 6), ("rank", 0), ("select", 2)]),
        ([11, 13], [("set_ref", 12), ("rank", 25), ("select", 2)]),
        ([0, 1, 2, 3], [("set_ref", 3), ("rank", 3), ("select", 4)]),
        ([15], [("set_ref", 15), ("rank", 15), ("select", 1)]),
        ([2, 6, 10], [("set_ref", 5), ("rank", 15), ("select", 3)]),
        ([1, 3, 5, 7], [("set_ref", 4), ("rank", 7), ("select", 2)]),
        ([16, 32], [("set_ref", 48), ("rank", 48), ("select", 2)]),
        ([7, 14], [("set_ref", 9), ("rank", 23), ("select", 2)]),
        ([3, 6, 12], [("set_ref", 9), ("rank", 21), ("select", 3)]),
        ([5, 10, 20, 40], [("set_ref", 31), ("rank", 63), ("select", 4)]),
        ([1, 4, 16, 64], [("set_ref", 21), ("rank", 85), ("select", 4)]),
        ([2, 8, 32], [("set_ref", 10), ("rank", 42), ("select", 3)]),
        ([9, 18, 36], [("set_ref", 27), ("rank", 63), ("select", 3)]),
        ([1, 2, 4, 8, 16], [("set_ref", 31), ("rank", 31), ("select", 5)]),
    ]

def gen_large(rng):
    cases = []
    for _ in range(3):
        stream = [rng.randrange(0, 131072) for _ in range(20000)]
        queries = []
        for _ in range(20000):
            t = rng.random()
            if t < 0.15:
                queries.append(("set_ref", rng.randrange(0, 131072)))
            elif t < 0.60:
                queries.append(("rank", rng.randrange(0, 131072)))
            else:
                queries.append(("select", rng.randrange(1, 20001)))
        cases.append((stream, queries))
    return cases
