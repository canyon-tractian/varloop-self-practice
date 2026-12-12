import random

SPEC = '''
two_level_prefix_suffix_xor_rank(a, queries)

Given a list a of n integers and a list queries of query tuples, maintain the array under point updates and answer rank/select queries about two-level prefix/suffix XOR keys.

Definitions:
- prefix xor p_i = a[0] xor ... xor a[i] for 0 <= i < n.
- suffix xor s_i = a[i] xor ... xor a[n-1] for 0 <= i < n.
- key(i) = p_i xor s_i.
- T = xor of all a[j].

Queries:
- ("update", i, v): set a[i] to v. 0 <= i < n and 0 <= v < 2^20. Produces no answer.
- ("rank", x): return the number of indices i in [0, n) such that key(i) <= x.
- ("select", k): return the kth smallest key(i), 1-based. If k < 1 or k > n, return -1.

Return a list containing one answer for each rank/select query, in the order they appear. Updates produce no output.

Limits: 0 <= n <= 50000, 0 <= len(queries) <= 50000, 0 <= a[i], v < 2^20, x is an integer and may be negative, and k is an integer. A correct solution must handle the largest inputs in about one second.

Worked example:
a = [1, 2, 3]
queries = [("update", 1, 0), ("rank", 0), ("select", 1), ("select", 2)]

After the update, a = [1, 0, 3], T = 2, and keys are [3, 2, 1].
rank(0) = 0, select(1) = 1, select(2) = 2.
Return [0, 1, 2].
'''

ENTRY = "two_level_prefix_suffix_xor_rank"

def brute(a, queries):
    arr = list(a)
    answers = []

    def keys(values):
        n = len(values)
        p = [0] * n
        s = [0] * n
        acc = 0
        for i, x in enumerate(values):
            acc ^= x
            p[i] = acc
        acc = 0
        for i in range(n - 1, -1, -1):
            acc ^= values[i]
            s[i] = acc
        return [p[i] ^ s[i] for i in range(n)]

    for query in queries:
        op = query[0]
        if op == "update":
            _, i, v = query
            arr[i] = v
        elif op == "rank":
            _, x = query
            answers.append(sum(1 for key in keys(arr) if key <= x))
        elif op == "select":
            _, k = query
            n = len(arr)
            if k < 1 or k > n:
                answers.append(-1)
            else:
                answers.append(sorted(keys(arr))[k - 1])
        else:
            raise ValueError("unknown query")
    return answers

def gen_small(rng):
    cases = [
        ([], []),
        ([], [("rank", 10), ("select", 1)]),
        ([0], [("rank", 0), ("select", 1)]),
        ([5], [("rank", 4), ("rank", 5), ("select", 1)]),
        ([3, 3], [("rank", 0), ("rank", 6), ("select", 1), ("select", 2)]),
        ([7, 1, 7], [("rank", 0), ("rank", 6), ("select", 1), ("select", 2), ("select", 3)]),
        ([0, 0, 0], [("rank", 0), ("select", 3)]),
        ([2 ** 20 - 1] * 3, [("rank", 2 ** 20 - 1), ("select", 2)]),
        ([1, 2, 3], [("update", 1, 0), ("rank", 0), ("select", 1), ("select", 2)]),
        ([1, 2, 3], [("update", 1, 2), ("rank", 3), ("select", 3)]),
        ([1, 2], [("select", 0), ("select", 3)]),
        ([1, 2], [("rank", -1)]),
        ([9, 9, 9, 9], [("rank", 0), ("select", 4)]),
        ([1, 2, 4, 8], [("rank", 0), ("rank", 15), ("select", 1), ("select", 4)]),
        ([2, 3, 1], [("update", 0, 3), ("rank", 0), ("select", 1)]),
        ([5, 5, 5], [("rank", 5), ("select", 2)]),
        ([0, 5, 0, 5], [("rank", 5), ("select", 2)]),
        ([2 ** 20 - 1, 0], [("rank", 2 ** 20 - 1), ("select", 1), ("select", 2)]),
        ([4, 4, 4, 4, 4], [("rank", 4), ("select", 3)]),
        ([6, 3, 5], [("rank", 2), ("rank", 7), ("select", 1), ("select", 3)]),
    ]
    for _ in range(12):
        n = rng.randint(0, 5)
        a = [rng.randint(0, 7) for _ in range(n)]
        queries = []
        for _ in range(rng.randint(0, 7)):
            r = rng.random()
            if n == 0 or r < 0.35:
                queries.append(("rank", rng.randint(-1, 7)))
            elif r < 0.7:
                queries.append(("select", rng.randint(0, n + 1)))
            else:
                queries.append(("update", rng.randrange(n), rng.randint(0, 7)))
        cases.append((a, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 50000
        a = [rng.randint(0, 2 ** 20 - 1) for _ in range(n)]
        queries = []
        for _ in range(50000):
            r = rng.random()
            if r < 0.45:
                queries.append(("rank", rng.randint(-1, 2 ** 20)))
            elif r < 0.8:
                queries.append(("select", rng.randint(0, n + 1)))
            else:
                queries.append(("update", rng.randrange(n), rng.randint(0, 2 ** 20 - 1)))
        cases.append((a, queries))
    return cases
