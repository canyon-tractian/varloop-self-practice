SPEC = '''
sqrt_decomposed_fenwick_xor_range_point_query(n, queries)

You are given n coordinates, indexed 0 through n - 1, and an array A initially containing n zeros.
Coordinates are 0-based and inclusive.

The queries list contains q query tuples. Each query tuple is exactly one of:
- ("add", l, r, v): add the nonnegative integer v to every A[i] for l <= i <= r.
- ("xor", l, r, v): bitwise XOR v into every A[i] for l <= i <= r.
- ("query", l, r): compute the XOR of the parities (A[i] mod 2) for l <= i <= r.

For every ("query", l, r), append the resulting 0 or 1 value to the output list, in the order the query operations appear. Return that list of 0/1 integers.

Rules:
- 0 <= n <= 200000.
- 0 <= q <= 200000.
- For add/xor/query, 0 <= l <= r < n.
- For add/xor, 0 <= v < 2**64.
- A entries may grow; only their parity is observed.
- The solution must handle the largest sizes, n = 200000 and q = 200000, in about a second.

Worked example:
sqrt_decomposed_fenwick_xor_range_point_query(4, [
    ("add", 0, 2, 1),
    ("xor", 1, 3, 2),
    ("query", 0, 3),
    ("query", 0, 1),
])
returns [1, 0].
'''

ENTRY = "sqrt_decomposed_fenwick_xor_range_point_query"

def brute(n, queries):
    a = [0] * n
    out = []
    for query in queries:
        if query[0] == "add":
            _, l, r, v = query
            for i in range(l, r + 1):
                a[i] += v
        elif query[0] == "xor":
            _, l, r, v = query
            for i in range(l, r + 1):
                a[i] ^= v
        elif query[0] == "query":
            _, l, r = query
            acc = 0
            for i in range(l, r + 1):
                acc ^= (a[i] & 1)
            out.append(acc)
        else:
            raise ValueError("unknown query")
    return out

def gen_small(rng):
    cases = [
        (0, []),
        (1, []),
        (1, [("query", 0, 0)]),
        (1, [("add", 0, 0, 1), ("query", 0, 0)]),
        (1, [("add", 0, 0, 2), ("query", 0, 0)]),
        (1, [("xor", 0, 0, 1), ("query", 0, 0)]),
        (1, [("xor", 0, 0, 2), ("query", 0, 0)]),
        (1, [("add", 0, 0, 2**64 - 1), ("query", 0, 0)]),
        (1, [("xor", 0, 0, 2**64), ("query", 0, 0)]),
        (2, [("add", 0, 1, 1), ("query", 0, 1)]),
        (2, [("add", 0, 1, 1), ("query", 0, 0), ("query", 1, 1)]),
        (3, [("add", 0, 2, 1), ("query", 0, 2)]),
        (3, [("xor", 0, 2, 3), ("query", 0, 2)]),
        (3, [("xor", 0, 2, 4), ("query", 0, 2)]),
        (4, [("add", 1, 2, 1), ("query", 0, 3)]),
        (4, [("add", 0, 3, 1), ("add", 1, 2, 1), ("query", 0, 3)]),
        (5, [("xor", 0, 4, 2**64 - 1), ("query", 0, 4)]),
        (5, [("add", 0, 4, 2**64), ("query", 0, 4)]),
        (2, [("add", 0, 0, 1), ("add", 1, 1, 1), ("query", 0, 1)]),
        (2, [("add", 0, 1, 1), ("add", 0, 1, 1), ("query", 0, 1)]),
    ]
    for _ in range(12):
        n = rng.randint(0, 6)
        q = 0 if n == 0 else rng.randint(0, 8)
        queries = []
        for _ in range(q):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            if rng.random() < 0.35:
                v = rng.choice([0, 1, 2, 3, 2**64 - 1, 2**64])
                queries.append((rng.choice(["add", "xor"]), l, r, v))
            else:
                queries.append(("query", l, r))
        cases.append((n, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        q = 200000
        queries = []
        for _ in range(q):
            l = rng.randrange(n)
            r = rng.randrange(l, n)
            if rng.random() < 0.55:
                v = rng.getrandbits(64)
                queries.append((rng.choice(["add", "xor"]), l, r, v))
            else:
                queries.append(("query", l, r))
        cases.append((n, queries))
    return cases
