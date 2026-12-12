import random

SPEC = '''
sliding_xor_basis_rank_decrease(ops)

ops is a list of operation tuples. Each operation is either:
  ("insert", x)  -- append-only insertion of nonnegative integer x into an XOR basis over GF(2)
  ("query", t)   -- query whether target t can be represented from the current basis

Return a list of integers, one per query in the order the queries appear.
For a query t:
  - If t is in the span of the current basis, return the minimum number of basis vectors whose XOR equals t.
  - Otherwise return -1.

Rules:
  - Insertions are append-only; there is no deletion or update of existing basis vectors.
  - x and t are nonnegative integers less than 2^64.
  - The current basis is the basis after all inserts before the query.
  - The representation of a representable target in a basis is unique, so the minimum number is well-defined.

Input limits:
  - ops length up to 120000.
  - x and t up to 2^64 - 1.
  - At most 120000 queries.
  - A correct solution must handle the largest allowed inputs in about one second.

Worked example:
  ops = [("insert", 10), ("insert", 6), ("query", 12), ("query", 13)]
  returns [2, -1]
  because 10 XOR 6 = 12, while 13 is not in the span of {10, 6}.
'''

ENTRY = "sliding_xor_basis_rank_decrease"

def brute(ops):
    basis = [0] * 65
    out = []
    for op in ops:
        kind = op[0]
        if kind == "insert":
            v = op[1]
            while v:
                b = v.bit_length() - 1
                if basis[b]:
                    v ^= basis[b]
                else:
                    basis[b] = v
                    break
        elif kind == "query":
            v = op[1]
            used = 0
            ok = True
            for b in range(64, -1, -1):
                if (v >> b) & 1:
                    if basis[b] == 0:
                        ok = False
                        break
                    v ^= basis[b]
                    used += 1
            if not ok or v != 0:
                out.append(-1)
            else:
                out.append(used)
        else:
            raise ValueError("unknown operation")
    return out

def gen_small(rng):
    ops_list = [
        [],
        [("insert", 5)],
        [("insert", 5), ("query", 5)],
        [("insert", 5), ("query", 6)],
        [("query", 1)],
        [("insert", 0), ("query", 0)],
        [("insert", 0), ("insert", 0), ("query", 0)],
        [("insert", 0b1010), ("insert", 0b0110), ("query", 0b1100)],
        [("insert", 0b1010), ("insert", 0b0110), ("query", 0b1101)],
        [("insert", 0b1111), ("insert", 0b1111), ("query", 0b1111)],
        [("insert", 1 << 63), ("query", 1 << 63)],
        [("insert", (1 << 64) - 1), ("query", (1 << 64) - 1)],
        [("insert", 0b1000), ("insert", 0b0100), ("insert", 0b0010), ("insert", 0b0001), ("query", 0b1111)],
        [("insert", 0b1000), ("insert", 0b0100), ("insert", 0b0010), ("insert", 0b0001), ("query", 0b1001)],
        [("insert", 0b1100), ("insert", 0b0011), ("query", 0b1111)],
        [("insert", 0b1100), ("insert", 0b0011), ("query", 0b1110)],
        [("insert", 7), ("query", 3), ("insert", 5), ("query", 6)],
        [("insert", 7), ("query", 7), ("insert", 5), ("query", 2)],
    ]
    for _ in range(12):
        n = rng.randint(0, 8)
        ops = []
        for _ in range(n):
            if rng.random() < 0.55:
                ops.append(("insert", rng.randint(0, 15)))
            else:
                ops.append(("query", rng.randint(0, 15)))
        ops_list.append(ops)
    return [(ops,) for ops in ops_list]

def gen_large(rng):
    cases = []
    for _ in range(3):
        ops = []
        for i in range(120000):
            if i % 3 == 2:
                ops.append(("query", rng.getrandbits(64)))
            else:
                ops.append(("insert", rng.getrandbits(64)))
        cases.append((ops,))
    return cases
