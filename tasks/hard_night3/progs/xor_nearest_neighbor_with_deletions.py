import random

SPEC = '''
xor_nearest_neighbor_with_deletions(bit_length, operations, queries)

Maintain a dynamic set of bit vectors of length bit_length under insert and delete operations, then answer nearest-query xor distance queries for an offline batch.

Signature:
    xor_nearest_neighbor_with_deletions(bit_length, operations, queries)

Arguments:
    bit_length: int, 1 <= bit_length <= 20.
    operations: list of ["insert", mask] or ["delete", mask]. Each mask is an int with 0 <= mask < 2**bit_length.
    queries: list of ints, each 0 <= mask < 2**bit_length.

Rules:
    Operations are applied in order.
    Inserting an already present vector is a no-op.
    Deleting an absent vector is a no-op.
    After all operations, queries are answered against the final set.
    The distance between two vectors is the Hamming distance, equivalently the number of 1 bits in their xor.
    For each query, return the minimum distance to any vector currently in the set.
    If the set is empty, return -1 for that query.
    Ties do not matter because only the distance is returned.
    Return a list of ints with the same length as queries.

Input size limits:
    bit_length <= 20
    len(operations) <= 120000
    len(queries) <= 60000
    All masks are < 2**bit_length.
    A correct solution must handle the largest sizes in about a second.

Worked example:
    bit_length = 3
    operations = [("insert", 5), ("insert", 6), ("delete", 5)]
    queries = [0, 7, 3]
    After the operations the set is {6}.
    Distances: 0 xor 6 = 6 has two 1 bits; 7 xor 6 = 1 has one 1 bit; 3 xor 6 = 5 has two 1 bits.
    Return [2, 1, 2].
'''

ENTRY = "xor_nearest_neighbor_with_deletions"


def brute(bit_length, operations, queries):
    s = set()
    for op, mask in operations:
        if op == "insert":
            s.add(mask)
        elif op == "delete":
            s.discard(mask)
        else:
            raise ValueError("unknown operation")
    out = []
    for q in queries:
        if not s:
            out.append(-1)
            continue
        best = None
        for x in s:
            d = bin(q ^ x).count("1")
            if best is None or d < best:
                best = d
        out.append(best)
    return out


def gen_small(rng):
    cases = [
        (1, [], []),
        (1, [], [0]),
        (1, [("insert", 0)], [1]),
        (1, [("insert", 0), ("delete", 0)], [1]),
        (1, [("delete", 1)], [0]),
        (2, [("insert", 0)], [3]),
        (2, [("insert", 1), ("insert", 2)], [3]),
        (2, [("insert", 0), ("insert", 3)], [1]),
        (2, [("insert", 3), ("delete", 3), ("insert", 3)], [0]),
        (3, [("insert", 7)], [0]),
        (3, [("insert", 0)], [7]),
        (3, [("insert", 5), ("delete", 5)], [5]),
        (3, [("insert", 5), ("insert", 5)], [5]),
        (4, [("insert", 15)], [0]),
        (4, [("insert", 0), ("insert", 15)], [8]),
        (4, [("insert", 9), ("insert", 6)], [12]),
        (5, [("insert", 31)], [0]),
        (5, [("insert", 0)], [31]),
        (5, [("insert", 10), ("delete", 10), ("insert", 10)], [10]),
        (6, [("insert", 63), ("insert", 0)], [32]),
        (6, [("insert", 1), ("insert", 2), ("insert", 4)], [7]),
        (7, [("insert", 127)], [0]),
        (7, [("insert", 0)], [127]),
        (8, [("insert", 255)], [0]),
        (8, [("insert", 0)], [255]),
    ]
    while len(cases) < 30:
        b = rng.randint(1, 4)
        limit = (1 << b) - 1
        ops = []
        for _ in range(rng.randint(0, 6)):
            ops.append((rng.choice(["insert", "delete"]), rng.randint(0, limit)))
        queries = [rng.randint(0, limit) for _ in range(rng.randint(0, 4))]
        cases.append((b, ops, queries))
    return cases[:30]


def gen_large(rng):
    cases = []
    for _ in range(3):
        b = 20
        limit = (1 << b) - 1
        ops = []
        for _ in range(120000):
            ops.append((rng.choice(["insert", "delete"]), rng.randint(0, limit)))
        queries = [rng.randint(0, limit) for _ in range(60000)]
        cases.append((b, ops, queries))
    return cases
