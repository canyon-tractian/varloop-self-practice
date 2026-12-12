SPEC = '''
sparse_xor_basis_cutoff_query(n, basis, updates, queries)

Vectors are nonnegative integers with bits 0..n-1. The current basis is a list of vectors; its span is the set of xors of subsets of the current basis list. Updates are applied in order to the basis list: ("add", v) appends v, and ("remove", v) removes one occurrence of v if present, otherwise does nothing.

For each query (target t, cutoff c), consider the coset { t xor b : b is in the current span }. Let m be the smallest nonnegative integer in that coset. The answer is True iff m < c, otherwise False. Return a list of booleans, one per query, in the same order.

Input limits: 1 <= n <= 64; len(basis) <= 22; len(updates) <= 30; len(queries) <= 1200; vectors are n-bit integers; cutoff is a nonnegative integer. The largest inputs must be solved in about one second.

Worked example:
sparse_xor_basis_cutoff_query(3, [5, 3], [], [(0, 4), (7, 1)])
returns [True, False]
because the span is {0, 5, 3, 6}; for t=0 the minimum coset element is 0 < 4, and for t=7 the minimum coset element is 1, which is not < 1.
'''

ENTRY = "sparse_xor_basis_cutoff_query"

def brute(n, basis, updates, queries):
    bs = list(basis)
    for op, v in updates:
        if op == "add":
            bs.append(v)
        elif op == "remove":
            if v in bs:
                bs.remove(v)
    out = []
    size = 1 << len(bs)
    for t, cutoff in queries:
        best = None
        for mask in range(size):
            x = 0
            for i in range(len(bs)):
                if (mask >> i) & 1:
                    x ^= bs[i]
            y = t ^ x
            if best is None or y < best:
                best = y
        out.append(best < cutoff)
    return out

def gen_small(rng):
    cases = [
        (1, [], [], [(0, 1)]),
        (1, [], [], [(1, 1)]),
        (1, [1], [], [(1, 2)]),
        (1, [1], [], [(0, 0)]),
        (2, [1], [], [(1, 1)]),
        (2, [1], [], [(1, 0)]),
        (3, [5, 3], [], [(0, 4), (7, 1)]),
        (3, [5, 3], [("add", 2)], [(7, 8)]),
        (4, [0b1010, 0b0110], [("remove", 0b1010)], [(0b1111, 16)]),
        (4, [0, 0], [("add", 0)], [(5, 1)]),
    ]
    while len(cases) < 25:
        n = rng.randint(1, 4)
        basis = [rng.getrandbits(n) for _ in range(rng.randint(0, 3))]
        updates = [(rng.choice(["add", "remove"]), rng.getrandbits(n)) for _ in range(rng.randint(0, 3))]
        queries = [(rng.getrandbits(n), rng.randint(0, (1 << n) + 1)) for _ in range(rng.randint(1, 4))]
        cases.append((n, basis, updates, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 64
        k = 22
        basis = []
        pivots = {}
        while len(basis) < k:
            v = rng.getrandbits(n)
            x = v
            while x:
                p = x.bit_length() - 1
                if p in pivots:
                    x ^= pivots[p]
                else:
                    pivots[p] = x
                    basis.append(x)
                    break
        updates = [(rng.choice(["add", "remove"]), rng.getrandbits(n)) for _ in range(30)]
        queries = []
        for i in range(1200):
            t = rng.getrandbits(n)
            if i == 0:
                cutoff = 0
            elif i == 1:
                cutoff = 2 ** 64
            else:
                cutoff = rng.getrandbits(64)
            queries.append((t, cutoff))
        cases.append((n, basis, updates, queries))
    return cases
