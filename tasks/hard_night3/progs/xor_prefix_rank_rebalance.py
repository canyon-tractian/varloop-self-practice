SPEC = '''
xor_prefix_rank_rebalance(ops)

Maintain a dynamic multiset of nonnegative integers under insertion-only operations and answer rank, predecessor, and prefix-xor queries.

Argument:
- ops: a list of operation tuples.
  - ("ins", x): insert integer x into the multiset.
  - ("query", x): ask about the current multiset.

For a query x, return a tuple:
- rank: the number of inserted elements <= x.
- pred: the largest inserted element strictly less than x, or None if there is none.
- prefix_xor: the xor of all inserted elements <= x.

The function returns a list of such tuples, one for each query operation, in query order. Insert operations produce no output.

Rules:
- Duplicates are allowed and counted separately.
- Values are integers from 0 to 1,000,000,000.
- ops contains only "ins" and "query".
- The solution must handle the largest sizes in about one second.
- Limits: each test has at most 80,000 operations; the three large tests together have at most 240,000 operations.

Worked example:
xor_prefix_rank_rebalance([("ins", 1), ("ins", 2), ("ins", 3), ("query", 2), ("query", 1), ("query", 4)])
returns [(2, 1, 3), (1, None, 1), (3, 3, 0)]
'''

ENTRY = "xor_prefix_rank_rebalance"

def brute(ops):
    elems = []
    out = []
    for op in ops:
        if op[0] == "ins":
            elems.append(op[1])
        elif op[0] == "query":
            x = op[1]
            le = [v for v in elems if v <= x]
            less = [v for v in elems if v < x]
            rank = len(le)
            pred = max(less) if less else None
            px = 0
            for v in le:
                px ^= v
            out.append((rank, pred, px))
        else:
            raise ValueError("unknown operation")
    return out

def gen_small(rng):
    tests = [
        [],
        [("ins", 5)],
        [("ins", 5), ("query", 5)],
        [("ins", 5), ("query", 4)],
        [("ins", 5), ("query", 6)],
        [("ins", 3), ("ins", 3), ("query", 3)],
        [("ins", 0), ("ins", 10 ** 9), ("query", 10 ** 9)],
        [("ins", 10 ** 9), ("query", 0)],
        [("ins", 7), ("ins", 2), ("ins", 9), ("query", 5), ("query", 7), ("query", 10)],
        [("ins", 1), ("ins", 2), ("ins", 3), ("ins", 4), ("query", 2), ("query", 3)],
        [("ins", 4), ("ins", 4), ("ins", 4), ("query", 4), ("query", 3), ("query", 5)],
        [("ins", 8), ("ins", 1), ("ins", 8), ("query", 8), ("query", 9)],
    ]
    for _ in range(16):
        ops = []
        for _ in range(rng.randint(0, 9)):
            if not ops or rng.random() < 0.6:
                ops.append(("ins", rng.randint(0, 6)))
            else:
                ops.append(("query", rng.randint(0, 6)))
        tests.append(ops)
    return [(ops,) for ops in tests]

def gen_large(rng):
    tests = []
    for _ in range(3):
        ops = []
        for _ in range(50_000):
            ops.append(("ins", rng.randint(0, 1_000_000_000)))
        for _ in range(30_000):
            ops.append(("query", rng.randint(0, 1_000_000_000)))
        tests.append((ops,))
    return tests
