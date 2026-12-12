SPEC = '''
streaming_kth_query_after_inserts(operations)

You are given an online sequence of operations. Each operation is a tuple:
- ("insert", x): insert integer x into the running multiset.
- ("query", k): ask for the k-th smallest value currently in the multiset.

The function must return a list of integers, one for each query operation, in the order the queries appear.

Rules:
- x is an integer in [-1000000000, 1000000000].
- k is a positive integer and is always valid: 1 <= k <= the number of insert operations seen so far.
- The k-th smallest value is 1-based: the smallest value is k=1.
- Duplicate values are kept as a multiset.
- If there are no query operations, return [].
- Do not modify the input list.
- The solution must handle the largest input sizes in about one second.
- Size limits: len(operations) <= 150000; the number of insert operations is at most 150000; k is at most the current number of inserted elements.

Worked example:
operations = [("insert", 5), ("insert", 1), ("query", 1), ("insert", 3), ("query", 2), ("query", 3)]
returns [1, 3, 5]
'''

ENTRY = "streaming_kth_query_after_inserts"

def brute(operations):
    values = []
    answers = []
    for op in operations:
        kind = op[0]
        if kind == "insert":
            values.append(op[1])
        elif kind == "query":
            k = op[1]
            answers.append(sorted(values)[k - 1])
        else:
            raise ValueError("unknown operation")
    return answers

def gen_small(rng):
    cases = []
    cases.append([])
    cases.append([("insert", 7), ("query", 1)])
    cases.append([("insert", 5), ("insert", 5), ("query", 1), ("query", 2)])
    cases.append([("insert", -1000000000), ("insert", 1000000000), ("query", 1), ("query", 2)])
    cases.append([("insert", 3), ("insert", 1), ("insert", 2), ("query", 1), ("query", 2), ("query", 3)])
    cases.append([("insert", 4), ("query", 1), ("insert", 4), ("query", 2), ("query", 1)])
    cases.append([("insert", -5), ("insert", -5), ("insert", 0), ("query", 2), ("query", 3)])
    cases.append([("insert", 10), ("insert", 9), ("insert", 8), ("insert", 7), ("query", 2), ("query", 4)])
    for _ in range(17):
        ops = []
        count = 0
        for _ in range(rng.randint(0, 12)):
            if not ops or rng.random() < 0.65:
                ops.append(("insert", rng.randint(-20, 20)))
                count += 1
            else:
                ops.append(("query", rng.randint(1, count)))
        cases.append(ops)
    while len(cases) < 25:
        ops = [("insert", rng.randint(-5, 5)) for _ in range(rng.randint(1, 6))]
        for k in range(1, len(ops) + 1):
            ops.append(("query", k))
        cases.append(ops)
    return [(ops,) for ops in cases]

def gen_large(rng):
    cases = []
    for _ in range(3):
        ops = []
        count = 0
        for i in range(150000):
            if i % 3 == 2 and count > 0:
                ops.append(("query", rng.randint(1, count)))
            else:
                ops.append(("insert", rng.randint(-1000000000, 1000000000)))
                count += 1
        cases.append(ops)
    return [(ops,) for ops in cases]
