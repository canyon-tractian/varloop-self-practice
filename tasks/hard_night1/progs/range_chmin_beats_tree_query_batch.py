SPEC = '''range_chmin_beats_tree_query_batch(n, values, operations)

You are given a dynamic array of length n and a sequence of online operations. Initially a[j] = values[j] for 0 <= j < n.

Each operation is one of:
- ("chmin", l, r, v): for every index j with l <= j <= r, replace a[j] by min(a[j], v).
- ("query", i): ask for the current value a[i].

Indices are 0-based and inclusive. Return a list of integers: the answers to the query operations, in the order they appear.

Constraints:
- 0 <= n <= 120000.
- values has length n.
- 0 <= len(operations) <= 120000.
- values and v are integers in [-1000000000, 1000000000].
- For chmin, 0 <= l <= r < n.
- For query, 0 <= i < n.
- The solution must handle the largest sizes in about one second.

Worked example:
n = 5
values = [5, 1, 4, 1, 5]
operations = [("chmin", 0, 2, 2), ("query", 1), ("chmin", 2, 4, 3), ("query", 0), ("query", 4)]

After the first chmin, the array is [2, 1, 2, 1, 5].
Query index 1 returns 1.
After the second chmin, the array is [2, 1, 2, 1, 3].
Query index 0 returns 2.
Query index 4 returns 3.

Return [1, 2, 3].
'''

ENTRY = "range_chmin_beats_tree_query_batch"

def brute(n, values, operations):
    a = list(values)
    out = []
    for op in operations:
        if op[0] == "chmin":
            _, l, r, v = op
            for j in range(l, r + 1):
                if v < a[j]:
                    a[j] = v
        elif op[0] == "query":
            _, i = op
            out.append(a[i])
        else:
            raise ValueError("unknown operation")
    return out

def gen_small(rng):
    cases = [
        (0, [], []),
        (1, [7], []),
        (1, [7], [("query", 0)]),
        (1, [7], [("chmin", 0, 0, 3), ("query", 0)]),
        (1, [7], [("chmin", 0, 0, 9), ("query", 0)]),
        (3, [5, 5, 5], [("chmin", 0, 2, 1), ("query", 0), ("query", 1), ("query", 2)]),
        (3, [2, 2, 2], [("chmin", 0, 2, 2), ("query", 1)]),
        (4, [9, 8, 7, 6], [("chmin", 1, 3, 10), ("query", 1), ("query", 3)]),
        (4, [9, 8, 7, 6], [("chmin", 1, 3, 5), ("query", 1), ("query", 2), ("query", 3)]),
        (2, [-5, 10], [("chmin", 0, 1, -10), ("query", 0), ("query", 1)]),
        (2, [-5, 10], [("chmin", 0, 1, 0), ("query", 0), ("query", 1)]),
        (5, [1, 2, 3, 4, 5], [("chmin", 0, 4, 3), ("query", 0), ("query", 2), ("query", 4)]),
        (5, [1, 2, 3, 4, 5], [("chmin", 1, 3, 2), ("query", 1), ("query", 2), ("query", 3)]),
        (5, [1, 2, 3, 4, 5], [("chmin", 1, 3, 2), ("chmin", 0, 4, 1), ("query", 2)]),
        (6, [6, 5, 4, 3, 2, 1], [("chmin", 0, 5, 4), ("query", 0), ("query", 3), ("query", 5)]),
        (6, [6, 5, 4, 3, 2, 1], [("chmin", 2, 4, 9), ("query", 2), ("query", 3), ("query", 4)]),
        (2, [1000000000, -1000000000], [("chmin", 0, 1, 0), ("query", 0), ("query", 1)]),
        (2, [-1000000000, 1000000000], [("chmin", 0, 1, -1000000000), ("query", 0), ("query", 1)]),
    ]
    while len(cases) < 28:
        n = rng.randint(0, 5)
        values = [rng.randint(-20, 20) for _ in range(n)]
        ops = []
        for _ in range(rng.randint(0, 7)):
            if n == 0:
                break
            if rng.random() < 0.55:
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                v = rng.randint(-20, 20)
                ops.append(("chmin", l, r, v))
            else:
                i = rng.randint(0, n - 1)
                ops.append(("query", i))
        cases.append((n, values, ops))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 120000
        values = [rng.randint(0, 1000000000) for _ in range(n)]
        ops = []
        for _ in range(120000):
            if rng.random() < 0.5:
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                v = rng.randint(0, 1000000000)
                ops.append(("chmin", l, r, v))
            else:
                i = rng.randint(0, n - 1)
                ops.append(("query", i))
        cases.append((n, values, ops))
    return cases
