SPEC = r'''
ternary_quantiles_with_deletions_budget(ops, budget)

Maintain a multiset of integers under insertion, deletion, and deletion-budget constraints, and answer order-statistic queries.

Arguments:
- ops: a list of operation tuples. Each tuple is one of:
  - ("insert", x): insert one occurrence of integer x.
  - ("delete", x): delete one occurrence of integer x if possible.
  - ("query", k): ask for the kth smallest current value, using 1-based indexing.
- budget: a nonnegative integer, the maximum number of successful delete operations allowed.

Rules:
- Insert always succeeds.
- A delete operation succeeds only if budget remains and x is present in the current multiset. It removes one occurrence of x and decrements budget by 1. Otherwise it has no effect.
- A query with k < 1 or k greater than the current multiset size returns None. Otherwise it returns the kth smallest current value.
- Return a list containing the answers to all query operations, in the order they appear.

Input size limits:
- ops length up to 120000.
- budget up to 60000.
- x is an integer from 0 to 10^9.
- k is an integer.
- The solution must handle the largest sizes in about one second.

Worked example:
ops = [("insert", 5), ("insert", 1), ("insert", 5), ("query", 1), ("query", 2), ("query", 3), ("delete", 5), ("query", 2), ("query", 3)]
budget = 1
Return [1, 5, 5, 5, None].
'''

ENTRY = "ternary_quantiles_with_deletions_budget"

def brute(ops, budget):
    values = []
    remaining = budget
    answers = []
    for op in ops:
        kind = op[0]
        if kind == "insert":
            values.append(op[1])
        elif kind == "delete":
            x = op[1]
            if remaining > 0 and x in values:
                values.remove(x)
                remaining -= 1
        elif kind == "query":
            k = op[1]
            ordered = sorted(values)
            if k < 1 or k > len(ordered):
                answers.append(None)
            else:
                answers.append(ordered[k - 1])
        else:
            raise ValueError("unknown operation")
    return answers

def gen_small(rng):
    cases = [
        ([], 0),
        ([("insert", 7), ("query", 1)], 0),
        ([("insert", 7), ("query", 2)], 0),
        ([("insert", 3), ("insert", 3), ("insert", 3), ("query", 2)], 0),
        ([("insert", 5), ("delete", 5), ("delete", 5), ("query", 1)], 1),
        ([("insert", 5), ("insert", 7), ("delete", 5), ("delete", 7), ("query", 1), ("query", 2)], 1),
        ([("insert", 0), ("insert", 10**9), ("query", 1), ("query", 2)], 0),
        ([("insert", 5), ("query", 0)], 0),
        ([("insert", 1), ("delete", 2), ("query", 1)], 1),
        ([("insert", 1), ("insert", 2), ("insert", 3), ("delete", 2), ("query", 1), ("query", 2), ("query", 3)], 1),
        ([("insert", 9), ("insert", 9), ("delete", 9), ("query", 1), ("query", 2)], 1),
        ([("insert", 4), ("insert", 1), ("insert", 4), ("query", 2), ("delete", 4), ("query", 1), ("query", 2)], 2),
        ([("insert", 2), ("insert", 8), ("insert", 5), ("delete", 5), ("query", 1), ("query", 2), ("query", 3)], 1),
        ([("insert", 6), ("query", 1), ("delete", 6), ("query", 1)], 1),
    ]
    while len(cases) < 30:
        ops = []
        for _ in range(rng.randint(0, 18)):
            r = rng.random()
            if r < 0.45:
                ops.append(("insert", rng.randint(0, 20)))
            elif r < 0.75:
                ops.append(("delete", rng.randint(0, 20)))
            else:
                ops.append(("query", rng.randint(0, 6)))
        cases.append((ops, rng.randint(0, 4)))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        ops = []
        for _ in range(120000):
            r = rng.random()
            if r < 0.45:
                ops.append(("insert", rng.randint(0, 10**9)))
            elif r < 0.70:
                ops.append(("delete", rng.randint(0, 10**9)))
            else:
                ops.append(("query", rng.randint(1, 20000)))
        cases.append((ops, rng.randint(20000, 40000)))
    return cases
