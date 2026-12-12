SPEC = '''
sliding_xor_quantile_batch_with_deletes(A, queries)

A is a list of n integers, 0 <= A[i] < 4096. queries is a list of query tuples.
Each query is one of:
  ("quantile", l, r, k): among current elements at inclusive indices l..r, return the kth smallest value, 1-based.
  ("xor_quantile", l, r, k, x): among current elements at inclusive indices l..r, sort by (value XOR x, value) and return the kth value.
  ("rank", l, r, v): return the number of current elements at inclusive indices l..r whose value is strictly less than v.
  ("delete", i): delete index i if it is not already deleted.

Queries are valid: 0 <= l <= r < n, 1 <= k <= current count in [l, r], delete indices are valid, and v is an integer.
Return a list with one answer for every non-delete query, in query order.

Limits: n <= 40000, len(queries) <= 40000, values and x are in [0, 4095]. A correct solution must finish all three large tests in about one second.

Worked example:
A = [1, 2, 3, 4]
queries = [("quantile", 0, 3, 2), ("xor_quantile", 0, 3, 1, 1), ("rank", 0, 3, 3), ("delete", 1), ("quantile", 0, 3, 2)]
Answer = [2, 1, 2, 3]
'''

ENTRY = "sliding_xor_quantile_batch_with_deletes"

def brute(A, queries):
    deleted = [False] * len(A)
    answers = []
    for q in queries:
        if q[0] == "delete":
            deleted[q[1]] = True
            continue
        l, r = q[1], q[2]
        vals = [A[i] for i in range(l, r + 1) if not deleted[i]]
        if q[0] == "quantile":
            answers.append(sorted(vals)[q[3] - 1])
        elif q[0] == "xor_quantile":
            k, x = q[3], q[4]
            answers.append(sorted(vals, key=lambda a: (a ^ x, a))[k - 1])
        elif q[0] == "rank":
            v = q[3]
            answers.append(sum(1 for a in vals if a < v))
        else:
            raise ValueError("unknown query")
    return answers

def gen_small(rng):
    tuples = [
        ([], []),
        ([7], [("quantile", 0, 0, 1)]),
        ([5, 5, 5], [("quantile", 0, 2, 2)]),
        ([0, 4095], [("quantile", 0, 1, 1), ("quantile", 0, 1, 2)]),
        ([1, 2, 3, 4], [("xor_quantile", 0, 3, 1, 1)]),
        ([1, 2, 3, 4], [("rank", 0, 3, 3)]),
        ([1, 2, 3, 4], [("delete", 1), ("quantile", 0, 3, 2)]),
        ([2, 2, 2], [("xor_quantile", 0, 2, 2, 3)]),
        ([9], [("delete", 0), ("rank", 0, 0, 10)]),
        ([4, 1, 3, 2], [("quantile", 0, 3, 3)]),
        ([8, 8, 8], [("rank", 0, 2, 8)]),
        ([8, 8, 8], [("rank", 0, 2, 9)]),
    ]
    for _ in range(20):
        n = rng.randint(0, 6)
        A = [rng.randint(0, 7) for _ in range(n)]
        queries = []
        deleted = [False] * n
        for _ in range(rng.randint(0, 10)):
            if n == 0:
                break
            if rng.random() < 0.25:
                i = rng.randrange(n)
                if not deleted[i]:
                    queries.append(("delete", i))
                    deleted[i] = True
                continue
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            vals = [A[i] for i in range(l, r + 1) if not deleted[i]]
            if not vals:
                continue
            t = rng.random()
            if t < 0.4:
                queries.append(("quantile", l, r, rng.randint(1, len(vals))))
            elif t < 0.7:
                queries.append(("xor_quantile", l, r, rng.randint(1, len(vals)), rng.randint(0, 7)))
            else:
                queries.append(("rank", l, r, rng.randint(0, 8)))
        tuples.append((A, queries))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 40000
        q = 40000
        A = [rng.randint(0, 4095) for _ in range(n)]
        protected = set(range(0, n, 1000))
        queries = []
        deleted = [False] * n
        for _ in range(q):
            if rng.random() < 0.25:
                for _ in range(20):
                    i = rng.randrange(n)
                    if i not in protected and not deleted[i]:
                        queries.append(("delete", i))
                        deleted[i] = True
                        break
                continue
            l = rng.randint(0, n - 1)
            r = min(n - 1, l + rng.randint(1000, 2000))
            t = rng.random()
            if t < 0.35:
                queries.append(("quantile", l, r, 1))
            elif t < 0.7:
                queries.append(("xor_quantile", l, r, 1, rng.randint(0, 4095)))
            else:
                queries.append(("rank", l, r, rng.randint(0, 4096)))
        tuples.append((A, queries))
    return tuples
