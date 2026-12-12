import random

SPEC = '''
dynamic_rank_xor_basis_batch(dim, initial_items, operations)

dim: nonnegative integer, the number of bits in each binary vector.
initial_items: list of (vector, label), where vector is an integer in [0, 2**dim) and label is 0 or 1.
operations: list of tuples, each one of:
  ("flip_all",)                 toggle the label of every current item
  ("insert", vector, label)    insert a new item with vector and label; if vector is linearly dependent
                               over GF(2) on the vectors of current items with the same label, increment
                               the conflict counter, otherwise add it
  ("query", label)              ask for the GF(2) rank of the vectors of current items with the given label

Return (ranks, conflicts), where ranks is the list of ranks returned by query operations in order, and
conflicts is the final conflict count.

Limits: dim <= 24, initial_items length <= 1500, operations length <= 6000. A solution must handle the
largest inputs in about a second.

Worked example:
dynamic_rank_xor_basis_batch(2, [], [("insert", 3, 0), ("insert", 1, 0), ("insert", 3, 0), ("flip_all",), ("query", 1), ("query", 0)])
returns ([2, 0], 1).
'''

ENTRY = "dynamic_rank_xor_basis_batch"

def brute(dim, initial_items, operations):
    items = [[int(v), int(l)] for v, l in initial_items]
    conflicts = 0
    ranks = []

    def rank_vectors(vectors):
        basis = [0] * dim
        for v in vectors:
            x = int(v)
            for b in range(dim - 1, -1, -1):
                if (x >> b) & 1:
                    if basis[b]:
                        x ^= basis[b]
                    else:
                        basis[b] = x
                        break
        return sum(1 for b in basis if b)

    for op in operations:
        if op[0] == "flip_all":
            for item in items:
                item[1] ^= 1
        elif op[0] == "insert":
            v = int(op[1])
            l = int(op[2])
            same = [item[0] for item in items if item[1] == l]
            if rank_vectors(same + [v]) == rank_vectors(same):
                conflicts += 1
            else:
                items.append([v, l])
        elif op[0] == "query":
            l = int(op[1])
            ranks.append(rank_vectors([item[0] for item in items if item[1] == l]))
    return (ranks, conflicts)

def gen_small(rng):
    edge = [
        (0, [], []),
        (1, [], [("query", 0)]),
        (1, [(1, 0)], [("query", 0), ("query", 1)]),
        (2, [], [("insert", 3, 0), ("insert", 1, 0), ("query", 0)]),
        (2, [], [("insert", 3, 0), ("insert", 3, 0), ("query", 0)]),
        (2, [(3, 0)], [("flip_all",), ("query", 1), ("query", 0)]),
        (3, [], [("insert", 7, 1), ("insert", 5, 1), ("insert", 2, 1), ("query", 1)]),
        (3, [], [("insert", 6, 0), ("insert", 3, 0), ("query", 0)]),
        (3, [], [("insert", 0, 0), ("query", 0)]),
        (2, [(1, 0), (1, 1)], [("query", 0), ("query", 1)]),
        (1, [(1, 0), (1, 1)], [("flip_all",), ("query", 0), ("query", 1)]),
        (2, [], [("insert", 2, 1), ("insert", 1, 1), ("insert", 3, 1), ("query", 1)]),
    ]
    tuples = list(edge)
    while len(tuples) < 32:
        dim = rng.randint(0, 3)
        n_items = rng.randint(0, 4)
        items = [(rng.getrandbits(dim), rng.randint(0, 1)) for _ in range(n_items)]
        ops = []
        for _ in range(rng.randint(0, 7)):
            r = rng.random()
            if r < 0.35:
                ops.append(("insert", rng.getrandbits(dim), rng.randint(0, 1)))
            elif r < 0.55:
                ops.append(("flip_all",))
            else:
                ops.append(("query", rng.randint(0, 1)))
        tuples.append((dim, items, ops))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        dim = 24
        items = [(rng.getrandbits(dim), rng.randint(0, 1)) for _ in range(1500)]
        ops = []
        for _ in range(6000):
            r = rng.random()
            if r < 0.50:
                ops.append(("insert", rng.getrandbits(dim), rng.randint(0, 1)))
            elif r < 0.65:
                ops.append(("flip_all",))
            else:
                ops.append(("query", rng.randint(0, 1)))
        tuples.append((dim, items, ops))
    return tuples
