import math
import random

SPEC = '''
xor_basis_rank_batch_point_updates(n, operations)

We work over GF(2). A vector is an integer bitmask v in [0, 2^n); bit i (0-based) is coordinate i.
The current set is a set of vectors. Operations are:
- ("add", v): insert v into the set. If v is already present, do nothing.
- ("remove", v): remove v from the set. If v is absent, do nothing.
- ("rank",): query the rank of the current set, i.e. the dimension of its GF(2)-span.
- ("member", t): query whether t is in the GF(2)-span of the current set.

Return a list of answers, in the order the rank/member queries appear. Rank answers are ints; member answers are bools.

Limits: 1 <= n <= 60. operations has length at most 3000, with at most 1500 add/remove operations and at most 1500 rank/member operations. All vector arguments are in [0, 2^n). The largest tests have n = 60, 1500 add/remove operations, and 1500 rank/member operations, and must finish in about a second.

Worked example:
n = 3
operations = [("add", 1), ("add", 2), ("rank",), ("member", 3), ("remove", 1), ("member", 1), ("rank",)]
output = [2, True, False, 1]
'''

ENTRY = "xor_basis_rank_batch_point_updates"


def brute(n, operations):
    present = set()
    answers = []
    for op in operations:
        tag = op[0]
        if tag == "add":
            present.add(op[1])
        elif tag == "remove":
            present.discard(op[1])
        elif tag == "rank":
            vals = {0}
            for v in present:
                vals |= {x ^ v for x in list(vals)}
            answers.append(int(round(math.log2(len(vals)))))
        elif tag == "member":
            t = op[1]
            vals = {0}
            for v in present:
                vals |= {x ^ v for x in list(vals)}
            answers.append(t in vals)
        else:
            raise ValueError("unknown operation")
    return answers


def gen_small(rng):
    return [
        (1, []),
        (1, [("rank",)]),
        (1, [("member", 0)]),
        (1, [("add", 0), ("rank",)]),
        (1, [("add", 1), ("rank",)]),
        (1, [("add", 1), ("add", 1), ("rank",)]),
        (1, [("add", 1), ("remove", 1), ("rank",)]),
        (1, [("remove", 1), ("rank",)]),
        (2, [("add", 0), ("add", 3), ("rank",)]),
        (2, [("add", 1), ("add", 2), ("rank",)]),
        (2, [("add", 1), ("add", 1), ("rank",)]),
        (2, [("add", 3), ("member", 1)]),
        (3, [("add", 1), ("member", 2)]),
        (3, [("add", 1), ("add", 2), ("member", 3)]),
        (3, [("add", 1), ("add", 2), ("member", 4)]),
        (3, [("add", 7), ("rank",)]),
        (3, [("add", 7), ("member", 3)]),
        (3, [("add", 5), ("add", 6), ("rank",)]),
        (4, [("add", 15), ("rank",)]),
        (4, [("add", 1), ("add", 2), ("add", 4), ("add", 8), ("rank",)]),
        (4, [("add", 1), ("add", 2), ("add", 3), ("rank",)]),
        (4, [("add", 1), ("add", 2), ("add", 3), ("member", 3)]),
        (4, [("add", 1), ("remove", 1), ("member", 1)]),
        (4, [("add", 1), ("add", 2), ("remove", 1), ("member", 1), ("rank",)]),
        (5, [("add", 31), ("member", 31), ("rank",)]),
    ]


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 60
        operations = []
        for _ in range(1500):
            v = rng.getrandbits(n)
            if rng.random() < 0.5:
                operations.append(("add", v))
            else:
                operations.append(("remove", v))
        for _ in range(1500):
            if rng.random() < 0.5:
                operations.append(("rank",))
            else:
                operations.append(("member", rng.getrandbits(n)))
        cases.append((n, operations))
    return cases
