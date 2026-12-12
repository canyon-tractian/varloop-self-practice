import random

SPEC = '''
xor_basis_order_statistic_batch(ops)

ops is a list of operations applied in order. Each operation is a list:
  ["insert", v]  -- insert nonnegative integer v (a bitset over n bits, 0 <= v < 2^n)
  ["query", k]   -- ask for the kth-order statistic of pivot ranks

Bit indices are 0-based from the least significant bit. For a nonzero vector v,
its pivot rank is v.bit_length() - 1. The zero vector has no pivot rank.

Maintain the standard xor basis over GF(2): inserting v reduces v by existing
basis vectors with the same highest set bit, and if the reduced vector is
nonzero it becomes a basis vector whose pivot rank is distinct from all other
basis vectors.

A query k returns the kth smallest pivot rank among the current basis
vectors, using 1-based k. If k is not between 1 and the number of basis
vectors, return -1.

Return a list of integers, one answer per query operation, in query order.

Limits: n <= 40 bits; total ops <= 100000 (at most 60000 inserts and 40000
queries); k <= 45. The largest inputs must be handled in about one second.

Worked example:
ops = [["insert", 10], ["insert", 6], ["query", 1], ["query", 2], ["query", 3]]
10 = 0b1010 has pivot rank 3; 6 = 0b0110 has pivot rank 2.
The basis pivot ranks are {2, 3}.
Return [2, 3, -1].
'''

ENTRY = "xor_basis_order_statistic_batch"

def brute(ops):
    basis = {}
    answers = []
    for op in ops:
        if op[0] == "insert":
            v = op[1]
            while v:
                p = v.bit_length() - 1
                if p in basis:
                    v ^= basis[p]
                else:
                    basis[p] = v
                    break
        elif op[0] == "query":
            k = op[1]
            pivots = sorted(basis)
            if 1 <= k <= len(pivots):
                answers.append(pivots[k - 1])
            else:
                answers.append(-1)
    return answers

def gen_small(rng):
    manual = [
        [],
        [["query", 1]],
        [["insert", 0], ["query", 1]],
        [["insert", 5], ["query", 1]],
        [["insert", 5], ["insert", 5], ["query", 1], ["query", 2]],
        [["insert", 6], ["insert", 10], ["query", 1], ["query", 2]],
        [["insert", 15], ["insert", 12], ["query", 1], ["query", 2]],
        [["insert", 1], ["insert", 2], ["insert", 4], ["insert", 8],
         ["query", 1], ["query", 2], ["query", 3], ["query", 4], ["query", 5]],
        [["insert", 0b1010], ["insert", 0b0110], ["query", 1], ["query", 2], ["query", 3]],
        [["insert", 9], ["insert", 9], ["insert", 1], ["query", 1], ["query", 2]],
        [["insert", 7], ["insert", 8], ["query", 1], ["query", 2]],
        [["insert", 3], ["insert", 6], ["insert", 12], ["query", 1], ["query", 2], ["query", 3]],
        [["insert", 0b1111], ["insert", 0b1100], ["insert", 0b0011],
         ["query", 1], ["query", 2], ["query", 3], ["query", 4]],
        [["query", 1], ["insert", 4], ["query", 1]],
        [["insert", 2], ["query", 2], ["insert", 1], ["query", 1], ["query", 2]],
        [["insert", 14], ["insert", 10], ["query", 1], ["query", 2]],
        [["insert", 0b1000], ["insert", 0b0100], ["insert", 0b0010], ["insert", 0b0001],
         ["query", 4], ["query", 1]],
        [["insert", 0b1111], ["insert", 0b1110], ["insert", 0b1101],
         ["query", 1], ["query", 2], ["query", 3]],
    ]
    cases = [(ops,) for ops in manual]
    while len(cases) < 25:
        ops = []
        for _ in range(rng.randint(0, 12)):
            if rng.random() < 0.6:
                ops.append(["insert", rng.randint(0, 15)])
            else:
                ops.append(["query", rng.randint(1, 5)])
        cases.append((ops,))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        ops = []
        for _ in range(60000):
            ops.append(["insert", rng.getrandbits(40)])
        for _ in range(40000):
            ops.append(["query", rng.randint(1, 45)])
        cases.append((ops,))
    return cases
