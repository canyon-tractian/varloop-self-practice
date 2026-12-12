SPEC = '''
dynamic_median_bounded_insert_budget(operations, budget)

operations is a list of operation tuples. Each operation is either ("insert", value) or ("query",). value is an integer. budget is a nonnegative integer.

Process operations in order. An insert is accepted only while the number of accepted inserts is less than budget; otherwise it is ignored. A query appends the median of the current multiset to the answer list. If the multiset is empty, append None. Otherwise, sort the current values; if the count is odd, append the middle value; if even, append the average of the two middle values as a float.

Return a list containing one answer per query operation, in query order.

Limits: 0 <= len(operations) <= 20000; 0 <= budget <= len(operations); -1000000000 <= value <= 1000000000. The solution must handle the largest inputs in about one second.

Example:
operations = [("insert", 5), ("insert", 1), ("insert", 9), ("query",), ("insert", 3), ("query",)]
budget = 4
returns [5, 4.0]
'''

ENTRY = "dynamic_median_bounded_insert_budget"

def brute(operations, budget):
    values = []
    accepted = 0
    answers = []
    for op in operations:
        if op[0] == "insert":
            if accepted < budget:
                values.append(op[1])
                accepted += 1
        elif op[0] == "query":
            if not values:
                answers.append(None)
                continue
            s = sorted(values)
            n = len(s)
            mid = n // 2
            if n % 2 == 1:
                answers.append(s[mid])
            else:
                answers.append((s[mid - 1] + s[mid]) / 2)
    return answers

def gen_small(rng):
    cases = [
        ([], 0),
        ([("query",)], 0),
        ([("insert", 7), ("query",)], 1),
        ([("insert", 1), ("insert", 2), ("query",)], 2),
        ([("insert", 1), ("insert", 1), ("insert", 2), ("insert", 2), ("query",)], 4),
        ([("insert", 3), ("insert", 3), ("insert", 3), ("query",)], 3),
        ([("insert", 1), ("insert", 2), ("query",)], 1),
        ([("insert", 1), ("query",)], 0),
        ([("insert", -1000000000), ("insert", 1000000000), ("query",)], 2),
        ([("insert", -5), ("insert", 5), ("insert", 0), ("query",)], 3),
        ([("insert", 10), ("insert", 20), ("insert", 30), ("insert", 40), ("query",)], 4),
        ([("insert", 10), ("insert", 20), ("insert", 30), ("insert", 40), ("query",)], 3),
        ([("query",), ("insert", 4), ("query",)], 1),
        ([("insert", 5), ("query",), ("insert", 6), ("query",)], 2),
        ([("insert", 1), ("insert", 2), ("insert", 3), ("insert", 4), ("insert", 5), ("query",)], 5),
        ([("insert", 1), ("insert", 2), ("insert", 3), ("insert", 4), ("insert", 5), ("query",)], 4),
        ([("insert", 9), ("insert", 8), ("insert", 7), ("insert", 6), ("query",)], 4),
        ([("insert", -1), ("insert", -2), ("insert", -3), ("query",)], 3),
        ([("insert", 100), ("insert", 200), ("insert", 300), ("insert", 400), ("insert", 500), ("query",)], 5),
        ([("insert", 1), ("insert", 2), ("insert", 3), ("insert", 4), ("insert", 5), ("insert", 6), ("query",)], 6),
        ([("insert", 1), ("insert", 2), ("insert", 3), ("insert", 4), ("insert", 5), ("insert", 6), ("query",)], 5),
        ([("insert", 0), ("insert", 0), ("insert", 0), ("query",)], 3),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 10)
        ops = []
        for _ in range(n):
            if rng.random() < 0.55:
                ops.append(("insert", rng.randint(-20, 20)))
            else:
                ops.append(("query",))
        budget = rng.randint(0, n)
        cases.append((ops, budget))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 20000
        ops = []
        for _ in range(n):
            if rng.random() < 0.5:
                ops.append(("query",))
            else:
                ops.append(("insert", rng.randint(-1000000000, 1000000000)))
        budget = rng.randint(8000, 12000)
        cases.append((ops, budget))
    return cases
