SPEC = '''
dynamic_xor_basis_rank_after_delete(n, ops)

Maintain a multiset of n-bit vectors over GF(2) under insertion and deletion, and after each operation report two ranks.

Arguments:
- n: integer dimension, 1 <= n <= 60.
- ops: list of operations. Each operation is a tuple (op, v, q), where op is "insert" or "delete", v is an n-bit vector to insert or delete, and q is an n-bit query vector.

Rules:
- "insert" adds one copy of v to the multiset.
- "delete" removes one copy of v if one exists; otherwise it is ignored.
- rank_span is the dimension over GF(2) of the span of the distinct vectors present with positive multiplicity.
- rank_with_query is the dimension over GF(2) of the span of those present vectors together with q. Equivalently, it is rank_span + 1 when q is not in the current span, and rank_span otherwise.
- After each operation, append the pair (rank_span, rank_with_query) to the output list.
- Return a list of pairs, one per operation, in the same order as ops.

Input size limits:
- 1 <= n <= 60.
- 0 <= len(ops) <= 4000.
- Vectors are integers from 0 to 2^n - 1.
- The largest cases, n = 60 and len(ops) = 4000, must be handled in about one second.

Worked example:
dynamic_xor_basis_rank_after_delete(2, [("insert", 1, 2), ("insert", 2, 1), ("delete", 1, 3)])
returns [(1, 2), (2, 2), (1, 2)].
'''

ENTRY = "dynamic_xor_basis_rank_after_delete"


def brute(n, ops):
    counts = {}

    def rank(vectors):
        basis = [0] * n
        for v in vectors:
            x = v
            while x:
                b = x.bit_length() - 1
                if basis[b]:
                    x ^= basis[b]
                else:
                    basis[b] = x
                    break
        return sum(1 for b in basis if b)

    out = []
    for op, v, q in ops:
        if op == "insert":
            counts[v] = counts.get(v, 0) + 1
        elif op == "delete":
            if counts.get(v, 0) > 0:
                counts[v] -= 1
                if counts[v] == 0:
                    del counts[v]
        present = list(counts.keys())
        r = rank(present)
        r_q = rank(present + [q])
        out.append((r, r_q))
    return out


def gen_small(rng):
    return [
        (1, []),
        (1, [("insert", 1, 1)]),
        (1, [("insert", 0, 1)]),
        (1, [("insert", 1, 0)]),
        (1, [("insert", 1, 1), ("delete", 1, 1)]),
        (1, [("delete", 1, 1)]),
        (2, [("insert", 1, 1), ("insert", 1, 1), ("delete", 1, 1)]),
        (2, [("insert", 1, 2), ("insert", 2, 1)]),
        (2, [("insert", 3, 1), ("insert", 1, 3)]),
        (2, [("insert", 1, 3), ("insert", 2, 3), ("delete", 1, 3)]),
        (3, [("insert", 1, 2), ("insert", 2, 4), ("insert", 4, 1)]),
        (3, [("insert", 1, 1), ("insert", 2, 2), ("insert", 3, 3)]),
        (3, [("insert", 3, 1), ("insert", 1, 2)]),
        (3, [("insert", 5, 6), ("insert", 6, 5)]),
        (4, [("insert", 15, 1), ("insert", 1, 15)]),
        (4, [("insert", 15, 15), ("insert", 14, 1)]),
        (2, [("insert", 1, 3), ("insert", 2, 3), ("delete", 2, 3), ("delete", 2, 3)]),
        (2, [("insert", 3, 3), ("delete", 3, 3), ("insert", 3, 3)]),
        (1, [("insert", 1, 0), ("delete", 1, 0), ("insert", 1, 0)]),
        (2, [("insert", 0, 1), ("insert", 1, 0)]),
        (3, [("insert", 7, 7), ("insert", 1, 7), ("insert", 2, 7), ("insert", 4, 7)]),
        (3, [("insert", 5, 3), ("insert", 6, 5), ("insert", 3, 6)]),
        (4, [("insert", 8, 12), ("insert", 4, 12), ("insert", 2, 12), ("insert", 1, 12)]),
        (4, [("insert", 15, 0), ("insert", 1, 0), ("insert", 2, 0), ("insert", 4, 0), ("insert", 8, 0)]),
        (2, [("insert", 1, 1), ("insert", 2, 2), ("insert", 3, 3), ("delete", 1, 3), ("delete", 2, 3)]),
        (1, [("insert", 1, 1), ("insert", 1, 1), ("delete", 1, 1), ("delete", 1, 1), ("delete", 1, 1)]),
        (3, [("insert", 0, 0), ("insert", 0, 1), ("insert", 1, 0)]),
        (2, [("insert", 1, 2), ("insert", 3, 2), ("delete", 1, 2)]),
        (3, [("insert", 5, 7), ("insert", 3, 5), ("insert", 6, 7)]),
        (4, [("insert", 9, 10), ("insert", 6, 9), ("insert", 15, 10)]),
    ]


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 60
        ops = []
        for _ in range(4000):
            op = rng.choice(("insert", "delete"))
            v = rng.randint(0, (1 << n) - 1)
            q = rng.randint(0, (1 << n) - 1)
            ops.append((op, v, q))
        cases.append((n, ops))
    return cases
