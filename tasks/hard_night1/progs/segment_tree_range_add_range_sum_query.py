SPEC = '''
segment_tree_range_add_range_sum_query(n, values, queries)

Given an array of length n initialized with values, process queries in order and return the answers to all range-sum queries.

Arguments:
- n: integer, 0 <= n <= 200000.
- values: list of n integers, each with absolute value at most 10^9.
- queries: list of tuples (operation, left, right, delta), at most 200000 tuples.
  - operation is either "add" or "sum".
  - left and right are inclusive 0-based indices, 0 <= left <= right < n.
  - delta is an integer with absolute value at most 10^9. For "sum", delta is 0.

Rules:
- For ("add", left, right, delta), add delta to every element in values[left:right+1].
- For ("sum", left, right, 0), append the sum of values[left:right+1] to the output list.
- Return a list of integers containing exactly the sums from the "sum" queries, in query order.
- The solution must handle the largest sizes in about a second.

Worked example:
segment_tree_range_add_range_sum_query(5, [1, 2, 3, 4, 5], [("add", 1, 3, 10), ("sum", 0, 4, 0), ("sum", 1, 3, 0)])
returns [45, 39]
because the array becomes [1, 12, 13, 14, 5], whose total sum is 45 and whose indices 1 through 3 sum to 39.
'''

ENTRY = "segment_tree_range_add_range_sum_query"


def brute(n, values, queries):
    arr = list(values)
    out = []
    for operation, left, right, delta in queries:
        if operation == "add":
            for i in range(left, right + 1):
                arr[i] += delta
        elif operation == "sum":
            out.append(sum(arr[left:right + 1]))
        else:
            raise ValueError("unknown operation")
    return out


def gen_small(rng):
    cases = [
        (0, [], []),
        (1, [5], [("sum", 0, 0, 0)]),
        (2, [1, 2], [("sum", 0, 1, 0)]),
        (3, [1, 2, 3], [("add", 0, 2, 10), ("sum", 0, 2, 0)]),
        (3, [1, 2, 3], [("add", 1, 1, 100), ("sum", 0, 2, 0)]),
        (4, [0, 0, 0, 0], [("add", 0, 3, -5), ("sum", 0, 3, 0)]),
        (5, [10, 20, 30, 40, 50], [("add", 1, 3, 5), ("sum", 1, 3, 0)]),
        (5, [10, 20, 30, 40, 50], [("add", 0, 4, 1), ("sum", 0, 4, 0)]),
        (3, [-100, 100, 0], [("add", 0, 2, 1000), ("sum", 0, 2, 0)]),
        (2, [7, 8], [("sum", 0, 0, 0), ("sum", 1, 1, 0), ("sum", 0, 1, 0)]),
        (3, [1, 2, 3], [("add", 0, 0, 5), ("add", 2, 2, 7), ("sum", 0, 2, 0)]),
        (4, [1, 2, 3, 4], [("add", 1, 2, 10), ("sum", 0, 3, 0)]),
        (2, [-5, 5], [("add", 0, 1, 10), ("sum", 0, 0, 0), ("sum", 1, 1, 0)]),
        (1, [0], [("add", 0, 0, -1000000000), ("sum", 0, 0, 0)]),
        (3, [1000000000, -1000000000, 0], [("sum", 0, 2, 0)]),
        (5, [1, 2, 3, 4, 5], [("add", 0, 4, -1), ("sum", 0, 4, 0)]),
        (4, [9, 9, 9, 9], [("add", 0, 1, 1), ("add", 2, 3, 2), ("sum", 0, 3, 0)]),
        (6, [1, 1, 1, 1, 1, 1], [("add", 2, 3, 100), ("sum", 0, 5, 0)]),
    ]
    for _ in range(12):
        n = rng.randint(0, 6)
        values = [rng.randint(-20, 20) for _ in range(n)]
        queries = []
        for _ in range(rng.randint(0, 6)):
            if n == 0:
                break
            left = rng.randint(0, n - 1)
            right = rng.randint(left, n - 1)
            if rng.random() < 0.5:
                queries.append(("add", left, right, rng.randint(-20, 20)))
            else:
                queries.append(("sum", left, right, 0))
        cases.append((n, values, queries))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        values = [rng.randint(-1000000000, 1000000000) for _ in range(n)]
        queries = []
        for _ in range(200000):
            left = rng.randint(0, n - 1)
            right = rng.randint(left, n - 1)
            if rng.random() < 0.5:
                queries.append(("add", left, right, rng.randint(-1000000000, 1000000000)))
            else:
                queries.append(("sum", left, right, 0))
        cases.append((n, values, queries))
    return cases
