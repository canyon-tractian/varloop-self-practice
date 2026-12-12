import random

SPEC = '''
streaming_xor_selection_budget(ops)

You are given a list `ops` of operations. Each operation is a tuple:
- ("insert", x): insert nonnegative integer x into a multiset.
- ("query", k): ask for the XOR of the k smallest elements currently in the multiset.

Return a list containing one answer for each query operation, in the order the queries appear.

Rules:
- x is an integer with 0 <= x <= 2**31 - 1.
- k is an integer with 0 <= k <= current size of the multiset.
- XOR is bitwise XOR on nonnegative integers.
- The multiset may contain duplicates.
- If k = 0, the answer is 0.
- If k equals the current size, the answer is the XOR of all inserted elements.

Input size limits:
- len(ops) <= 40000.
- number of insert operations <= 20000.
- number of query operations <= 20000.
- x <= 2**31 - 1.
- A solution must handle the largest inputs in about one second.

Worked example:
ops = [("insert", 5), ("insert", 3), ("query", 1), ("insert", 9), ("query", 2)]
At the first query, the multiset is {3, 5}; the 1 smallest element is 3, so the answer is 3.
After inserting 9, the multiset is {3, 5, 9}; the 2 smallest elements are 3 and 5, whose XOR is 6.
Return [3, 6].
'''

ENTRY = "streaming_xor_selection_budget"

def brute(ops):
    values = []
    answers = []
    for op in ops:
        kind = op[0]
        if kind == "insert":
            values.append(op[1])
        elif kind == "query":
            k = op[1]
            total = 0
            for v in sorted(values)[:k]:
                total ^= v
            answers.append(total)
        else:
            raise ValueError("unknown operation")
    return answers

def gen_small(rng):
    cases = []

    def add(ops):
        cases.append((ops,))

    add([])
    add([("insert", 5)])
    add([("insert", 5), ("query", 0)])
    add([("insert", 5), ("query", 1)])
    add([("insert", 5), ("insert", 3), ("query", 2)])
    add([("insert", 7), ("insert", 7), ("insert", 7), ("query", 2)])
    add([("insert", 0), ("insert", 2**31 - 1), ("query", 2)])
    add([("insert", 0), ("query", 1)])
    add([("insert", 1), ("insert", 2), ("insert", 3), ("query", 3)])
    add([("insert", 8), ("insert", 4), ("insert", 2), ("insert", 1), ("query", 2)])
    add([("insert", 6), ("insert", 3), ("query", 1)])
    add([("insert", 6), ("insert", 3), ("query", 2)])
    add([("insert", 10), ("insert", 10), ("query", 2)])
    add([("insert", 12), ("insert", 8), ("insert", 4), ("query", 1)])
    add([("insert", 15), ("insert", 1), ("query", 1)])
    add([("insert", 9), ("insert", 9), ("insert", 9), ("query", 3)])
    add([("insert", 5), ("insert", 5), ("insert", 5), ("query", 1)])
    add([("insert", 2**31 - 1), ("insert", 2**31 - 1), ("query", 2)])
    add([("insert", 2**31 - 1), ("query", 1)])
    add([("insert", 0), ("insert", 0), ("query", 2)])

    while len(cases) < 25:
        ops = []
        size = 0
        for _ in range(rng.randint(0, 8)):
            if size == 0 or rng.random() < 0.55:
                ops.append(("insert", rng.randint(0, 15)))
                size += 1
            else:
                ops.append(("query", rng.randint(0, size)))
        add(ops)

    return cases

def gen_large(rng):
    cases = []
    for case in range(3):
        ops = []
        size = 0
        for i in range(40000):
            if i % 2 == 0:
                if case == 1:
                    x = rng.randint(0, 1000)
                else:
                    x = rng.randint(0, 2**31 - 1)
                ops.append(("insert", x))
                size += 1
            else:
                ops.append(("query", rng.randint(0, size)))
        cases.append((ops,))
    return cases
