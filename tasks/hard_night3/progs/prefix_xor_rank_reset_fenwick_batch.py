import itertools

SPEC = '''
prefix_xor_rank_reset_fenwick_batch

Signature:
prefix_xor_rank_reset_fenwick_batch(n, vectors, ops)

Input:
- n: number of bits per vector, 0 <= n <= 32.
- vectors: list of m vectors, each a list of n bits (0 or 1), 0 <= m <= 32.
- ops: list of operation tuples, 0 <= len(ops) <= 32.
  - ("xor_prefix", p): flip bits 0 through p-1 of every vector.
  - ("reset_prefix", p): set bits 0 through p-1 of every vector to 0.
  - ("query",): ask for the rank over GF(2) of the current set of vectors.
- p is always between 0 and n inclusive.

Output:
- Return exactly a list of integers: one rank for each ("query",) operation, in the order the query operations appear.
- Rank means the dimension of the span of the current vectors over GF(2). Duplicate vectors do not increase rank.

Limits:
- The largest cases have n = m = len(ops) = 32.
- A correct solution must handle all three largest cases in about one second.

Worked example:
n = 2
vectors = [[1, 0], [1, 1]]
ops = [("xor_prefix", 1), ("query",), ("reset_prefix", 1), ("query",)]

After xor_prefix 1, vectors become [[0, 0], [0, 1]], whose rank is 1.
The first query returns 1.
reset_prefix 1 leaves [[0, 0], [0, 1]] unchanged, so the second query returns 1.
Return [1, 1].
'''

ENTRY = "prefix_xor_rank_reset_fenwick_batch"

def brute(n, vectors, ops):
    def to_mask(v):
        mask = 0
        for i, b in enumerate(v):
            if b:
                mask |= 1 << i
        return mask

    def independent(masks):
        basis = {}
        for mask in masks:
            x = mask
            while x:
                b = x.bit_length() - 1
                if b in basis:
                    x ^= basis[b]
                else:
                    basis[b] = x
                    break
            else:
                return False
        return True

    def rank_brute(cur):
        masks = [to_mask(v) for v in cur]
        m = len(masks)
        best = 0
        for size in range(0, m + 1):
            for combo in itertools.combinations(range(m), size):
                if independent([masks[i] for i in combo]):
                    best = size
        return best

    cur = [list(map(int, v)) for v in vectors]
    out = []
    for op in ops:
        kind = op[0]
        if kind == "xor_prefix":
            p = op[1]
            for v in cur:
                for i in range(p):
                    v[i] ^= 1
        elif kind == "reset_prefix":
            p = op[1]
            for v in cur:
                for i in range(p):
                    v[i] = 0
        elif kind == "query":
            out.append(rank_brute(cur))
        else:
            raise ValueError("unknown operation")
    return out

def gen_small(rng):
    cases = [
        (0, [], []),
        (1, [], [("query",)]),
        (1, [[0]], [("query",)]),
        (1, [[1]], [("query",)]),
        (2, [[1, 0], [1, 0]], [("query",)]),
        (2, [[1, 0], [0, 1]], [("query",)]),
        (2, [[1, 1], [1, 1], [0, 0]], [("query",)]),
        (2, [[1, 0], [1, 1]], [("xor_prefix", 0), ("query",)]),
        (2, [[1, 0], [1, 1]], [("reset_prefix", 2), ("query",)]),
        (2, [[1, 0], [1, 1]], [("xor_prefix", 2), ("query",)]),
        (2, [[1, 0], [1, 1]], [("reset_prefix", 0), ("query",)]),
        (3, [[1, 0, 0], [0, 1, 0], [0, 0, 1]], [("xor_prefix", 1), ("query",), ("reset_prefix", 2), ("query",)]),
        (3, [[1, 1, 1], [1, 1, 1], [1, 1, 1]], [("query",)]),
        (3, [[1, 0, 1], [0, 1, 1], [1, 1, 0]], [("query",)]),
        (4, [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]], [("xor_prefix", 4), ("query",)]),
        (2, [[1, 1], [1, 0]], [("xor_prefix", 1), ("reset_prefix", 1), ("query",)]),
        (2, [[0, 0], [0, 0]], [("xor_prefix", 2), ("query",)]),
        (3, [[1, 1, 0], [1, 0, 1], [0, 1, 1]], [("reset_prefix", 1), ("query",)]),
        (1, [[1], [1], [1]], [("query",)]),
        (4, [[1, 1, 1, 1], [1, 1, 1, 1]], [("xor_prefix", 2), ("query",)]),
    ]
    while len(cases) < 25:
        n = rng.randint(0, 4)
        m = rng.randint(0, 5)
        vectors = [[rng.randint(0, 1) for _ in range(n)] for _ in range(m)]
        ops = []
        for _ in range(rng.randint(0, 6)):
            r = rng.random()
            if r < 0.4:
                ops.append(("xor_prefix", rng.randint(0, n)))
            elif r < 0.8:
                ops.append(("reset_prefix", rng.randint(0, n)))
            else:
                ops.append(("query",))
        cases.append((n, vectors, ops))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 32
        m = 32
        vectors = [[rng.randint(0, 1) for _ in range(n)] for _ in range(m)]
        ops = []
        for _ in range(32):
            r = rng.random()
            if r < 0.35:
                ops.append(("xor_prefix", rng.randint(0, n)))
            elif r < 0.70:
                ops.append(("reset_prefix", rng.randint(0, n)))
            else:
                ops.append(("query",))
        if not any(op[0] == "query" for op in ops):
            ops[-1] = ("query",)
        cases.append((n, vectors, ops))
    return cases
