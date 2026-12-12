SPEC = '''
range_add_range_sum_queries(a, queries)

Given an initial integer array `a` and a sequence of operations `queries`, return the results of the range-sum queries in order.

Signature:
    range_add_range_sum_queries(a, queries)

Arguments:
    a: list of n integers. 0 <= n <= 200000. Each value is an integer between -1000000000 and 1000000000 inclusive.
    queries: list of m operations. 0 <= m <= 200000. Each operation is a tuple:
        ("add", left, right, delta): add delta to every current element a[left:right+1], inclusive.
        ("sum", left, right): query the sum of the current elements a[left:right+1], inclusive.
        For n > 0, left and right satisfy 0 <= left <= right < n. For n == 0, queries must be empty.
        delta is an integer between -1000000000 and 1000000000 inclusive.

Rules:
    Operations are applied in the order given.
    "add" changes the array for all later operations.
    "sum" does not change the array.
    Return a list of integers, one per "sum" operation, in the order those operations appear.
    If there are no "sum" operations, return an empty list.
    The solution must handle the largest allowed sizes, n = 200000 and m = 200000, in about a second.

Worked example:
    a = [1, 2, 3, 4]
    queries = [("add", 0, 2, 10), ("sum", 0, 3), ("sum", 1, 2), ("add", 2, 3, 1), ("sum", 0, 3)]
    After the first add: [11, 12, 13, 4]
    After the second add: [11, 12, 14, 5]
    Return [40, 25, 42]
'''

ENTRY = "range_add_range_sum_queries"

def brute(a, queries):
    arr = list(a)
    out = []
    for op in queries:
        if op[0] == "add":
            _, left, right, delta = op
            for i in range(left, right + 1):
                arr[i] += delta
        elif op[0] == "sum":
            _, left, right = op
            out.append(sum(arr[left:right + 1]))
        else:
            raise ValueError("unknown operation")
    return out

def gen_small(rng):
    cases = [
        ([], []),
        ([5], []),
        ([5], [("sum", 0, 0)]),
        ([1, 2, 3], [("sum", 0, 2)]),
        ([1, 2, 3], [("add", 0, 2, 10), ("sum", 0, 2)]),
        ([-5, 7, -2], [("add", 0, 2, 100), ("sum", 0, 2)]),
        ([10, -10, 20], [("add", 0, 0, -3), ("sum", 0, 0)]),
        ([1, 2, 3, 4, 5], [("add", 1, 3, 5), ("sum", 1, 3), ("sum", 0, 4)]),
        ([0, 0, 0], [("add", 0, 2, 0), ("sum", 0, 2)]),
        ([7], [("add", 0, 0, -7), ("sum", 0, 0)]),
        ([3, 4, 5, 6], [("sum", 2, 2), ("add", 0, 3, 1), ("sum", 2, 2)]),
        ([1, 2, 3, 4], [("add", 0, 2, 10), ("sum", 0, 3), ("sum", 1, 2), ("add", 2, 3, 1), ("sum", 0, 3)]),
    ]
    for _ in range(20):
        n = rng.randint(0, 6)
        a = [rng.randint(-20, 20) for _ in range(n)]
        q = rng.randint(0, 8)
        queries = []
        for _ in range(q):
            if n == 0:
                break
            left = rng.randint(0, n - 1)
            right = rng.randint(left, n - 1)
            if rng.random() < 0.5:
                queries.append(("add", left, right, rng.randint(-10, 10)))
            else:
                queries.append(("sum", left, right))
        cases.append((a, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        m = 200000
        a = [rng.randint(-1000000, 1000000) for _ in range(n)]
        queries = []
        for _ in range(m):
            left = rng.randint(0, n - 1)
            right = rng.randint(left, n - 1)
            if rng.random() < 0.5:
                queries.append(("add", left, right, rng.randint(-1000000, 1000000)))
            else:
                queries.append(("sum", left, right))
        cases.append((a, queries))
    return cases
