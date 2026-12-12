import random

SPEC = '''
dynamic_quantile_rank_update_batch(initial, operations)

initial: list of ints, the starting multiset.
operations: list of tuples, applied in order. Each tuple is one of:
  ("add", x)     -- insert x into the multiset
  ("remove", x)  -- remove one occurrence of x if present; otherwise do nothing
  ("query", k)   -- ask for the kth smallest value in the current multiset

Return value: a list containing one entry for every ("query", k) operation, in the order those queries appear.
For a query, if k is not an integer, k < 1, or k is greater than the current multiset size, append None; otherwise append the kth smallest value (1-based).

Rules:
- The multiset may contain duplicate values.
- "remove" removes exactly one occurrence.
- Queries are answered after all prior operations in the same operations list have been applied.
- Values are integers in [-10^9, 10^9].
- k is an integer; valid answers are 1-based order statistics.
- Limits: len(initial) <= 30000, len(operations) <= 30000, and the three large test cases have about 30000 initial items and 30000 operations each. A correct solution must handle all three in about one second total.

Worked example:
initial = [3, 1, 2, 2]
operations = [("add", 5), ("remove", 2), ("query", 1), ("query", 2), ("query", 3), ("query", 4), ("query", 5)]
After add/remove the multiset is [1, 2, 3, 5].
Return: [1, 2, 3, 5, None]
'''

ENTRY = "dynamic_quantile_rank_update_batch"


def brute(initial, operations):
    arr = list(initial)
    out = []
    for op in operations:
        kind = op[0]
        if kind == "add":
            arr.append(op[1])
        elif kind == "remove":
            x = op[1]
            if x in arr:
                arr.remove(x)
        elif kind == "query":
            k = op[1]
            if not isinstance(k, int) or isinstance(k, bool) or k < 1 or k > len(arr):
                out.append(None)
            else:
                out.append(sorted(arr)[k - 1])
        else:
            raise ValueError("unknown operation")
    return out


def gen_small(rng):
    cases = [
        ([], []),
        ([], [("query", 1)]),
        ([], [("add", 5), ("query", 1)]),
        ([5], [("query", 1)]),
        ([5], [("query", 2)]),
        ([5], [("query", 0)]),
        ([5], [("query", -1)]),
        ([1, 1, 2, 2, 3], [("query", 1), ("query", 2), ("query", 3), ("query", 4), ("query", 5)]),
        ([-10**9, 10**9], [("query", 1), ("query", 2)]),
        ([7], [("add", 7), ("remove", 7), ("query", 1)]),
        ([1], [("remove", 2), ("query", 1)]),
        ([4, 4, 4], [("remove", 4), ("remove", 4), ("query", 1), ("query", 2)]),
        ([9, 1, 9, 1], [("query", 2), ("query", 3)]),
        ([2, 2, 2, 2], [("query", 4), ("query", 5)]),
        ([0], [("add", 0), ("query", 2)]),
        ([10, 20, 30], [("remove", 20), ("query", 2)]),
        ([3, 1, 2], [("add", 1), ("query", 2)]),
        ([8, 8, 1], [("remove", 8), ("query", 1), ("query", 2)]),
        ([6, 6, 6, 6, 6], [("query", 3)]),
        ([-5, 5], [("add", -5), ("query", 1), ("query", 3)]),
    ]
    for _ in range(12):
        n = rng.randint(0, 8)
        initial = [rng.randint(-20, 20) for _ in range(n)]
        ops = []
        for _ in range(rng.randint(0, 12)):
            r = rng.random()
            if r < 0.35:
                ops.append(("add", rng.randint(-20, 20)))
            elif r < 0.65:
                ops.append(("remove", rng.randint(-20, 20)))
            else:
                ops.append(("query", rng.randint(-1, 10)))
        cases.append((initial, ops))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        initial = [rng.randint(1, 10000) for _ in range(30000)]
        ops = []
        for _ in range(30000):
            r = rng.random()
            if r < 0.35:
                ops.append(("add", rng.randint(1, 10000)))
            elif r < 0.65:
                ops.append(("remove", rng.randint(1, 10000)))
            else:
                ops.append(("query", rng.randint(1, 40000)))
        cases.append((initial, ops))
    return cases
