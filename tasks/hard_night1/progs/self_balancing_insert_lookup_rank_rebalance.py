import random

SPEC = '''
Implement self_balancing_insert_lookup_rank_rebalance(ops).

`ops` is a list of operations. Each operation is a two-element list `[kind, value]`, where:
- `kind` is one of `"insert"`, `"lookup"`, `"predecessor"`, or `"rank"`.
- `value` is an integer key or query key.

Keys are integers in the inclusive range `[0, 1000000]`. At most 150000 operations are given. Duplicate inserts are ignored.

Return a list containing the results of `lookup`, `predecessor`, and `rank` operations, in the order they appear. `insert` operations produce no output.

Rules:
- `["insert", x]`: insert `x` into the current set. If `x` is already present, do nothing.
- `["lookup", x]`: append `1` if `x` is present, otherwise append `0`.
- `["predecessor", x]`: append the largest present key strictly less than `x`, or `-1` if there is none.
- `["rank", x]`: append the number of present keys strictly less than `x`.

Input size limits: up to 150000 operations, with keys in `[0, 1000000]`. A correct solution must handle the largest cases in about a second.

Worked example:
ops = [["insert", 5], ["insert", 3], ["insert", 7], ["lookup", 5], ["predecessor", 6], ["rank", 6], ["insert", 3], ["rank", 4]]
returns [1, 5, 2, 1]
'''

ENTRY = "self_balancing_insert_lookup_rank_rebalance"


def brute(ops):
    keys = set()
    out = []
    for op in ops:
        kind = op[0]
        value = op[1]
        if kind == "insert":
            keys.add(value)
        elif kind == "lookup":
            out.append(1 if value in keys else 0)
        elif kind == "predecessor":
            pred = -1
            for k in keys:
                if k < value and k > pred:
                    pred = k
            out.append(pred)
        elif kind == "rank":
            out.append(sum(1 for k in keys if k < value))
        else:
            raise ValueError("unknown operation")
    return out


def gen_small(rng):
    cases = [
        [],
        [["insert", 10]],
        [["insert", 10], ["lookup", 10]],
        [["insert", 10], ["lookup", 11]],
        [["insert", 10], ["predecessor", 10]],
        [["insert", 10], ["insert", 4], ["predecessor", 10]],
        [["insert", 10], ["rank", 10]],
        [["insert", 10], ["insert", 4], ["insert", 7], ["rank", 8]],
        [["insert", 5], ["insert", 5], ["rank", 6]],
        [["insert", 5], ["insert", 5], ["lookup", 5], ["rank", 5]],
        [["insert", 0], ["lookup", 0], ["predecessor", 0], ["rank", 0]],
        [["insert", 1000000], ["lookup", 1000000], ["predecessor", 1000000], ["rank", 1000000]],
        [["insert", 0], ["insert", 1000000], ["predecessor", 1000000], ["rank", 1000000]],
        [["insert", 5], ["predecessor", 1000000], ["rank", 1000000]],
        [["insert", 5], ["predecessor", 5], ["rank", 5]],
        [["insert", 2], ["insert", 8], ["insert", 5], ["predecessor", 7], ["predecessor", 9], ["predecessor", 2]],
        [["insert", 9], ["insert", 1], ["insert", 5], ["rank", 5], ["rank", 6], ["rank", 10]],
        [["insert", 3], ["lookup", 3], ["insert", 1], ["rank", 2], ["insert", 2], ["rank", 2]],
        [["insert", 5], ["insert", 5], ["predecessor", 6]],
        [["insert", 5], ["rank", 5], ["rank", 6]],
        [["insert", 7], ["insert", 7], ["lookup", 7]],
        [["insert", 7], ["predecessor", 7]],
    ]
    for _ in range(10):
        n = rng.randint(0, 12)
        ops = []
        for _ in range(n):
            r = rng.random()
            if r < 0.45:
                ops.append(["insert", rng.randint(0, 12)])
            elif r < 0.65:
                ops.append(["lookup", rng.randint(0, 12)])
            elif r < 0.82:
                ops.append(["predecessor", rng.randint(0, 12)])
            else:
                ops.append(["rank", rng.randint(0, 12)])
        cases.append(ops)
    return [(ops,) for ops in cases]


def gen_large(rng):
    cases = []
    for _ in range(3):
        ops = []
        for _ in range(150000):
            r = rng.random()
            if r < 0.55:
                ops.append(["insert", rng.randint(0, 1000000)])
            elif r < 0.70:
                ops.append(["lookup", rng.randint(0, 1000000)])
            elif r < 0.85:
                ops.append(["predecessor", rng.randint(0, 1000000)])
            else:
                ops.append(["rank", rng.randint(0, 1000000)])
        cases.append((ops,))
    return cases
