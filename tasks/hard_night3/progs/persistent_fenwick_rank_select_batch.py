import random

SPEC = """
persistent_fenwick_rank_select_batch(n, updates, queries)

You are given an array A of length n, initially all zeros. The updates list is applied in order. Each update is [i, v] and sets A[i] = v. Time t (0 <= t <= len(updates)) means after t updates have been applied.

Each query is [t, kind, arg]:
- kind "rank": return the number of elements in A after t updates whose value is <= arg.
- kind "select": arg is a 1-based rank k. If 1 <= k <= n, return the kth smallest value in A after t updates; otherwise return -1.

Return a list of q integers, one answer per query, in query order.

Constraints: 1 <= n <= 100000, 0 <= len(updates) <= 100000, 0 <= len(queries) <= 100000, 0 <= v <= 10**9, 0 <= t <= len(updates). All arguments are plain Python literals. The solution must handle the largest inputs in about one second.

Worked example:
persistent_fenwick_rank_select_batch(3, [[0,5],[1,1],[2,5]], [[0,"rank",10],[2,"rank",5],[3,"select",1],[3,"select",2],[3,"select",4],[1,"select",1]])
returns [3, 3, 1, 5, -1, 0].
"""

ENTRY = "persistent_fenwick_rank_select_batch"

def brute(n, updates, queries):
    answers = []
    for t, kind, arg in queries:
        A = [0] * n
        for i in range(t):
            idx, v = updates[i]
            A[idx] = v
        if kind == "rank":
            answers.append(sum(1 for x in A if x <= arg))
        elif kind == "select":
            s = sorted(A)
            if 1 <= arg <= n:
                answers.append(s[arg - 1])
            else:
                answers.append(-1)
        else:
            raise ValueError("unknown query kind")
    return answers

def gen_small(rng):
    edge = [
        (1, [], [(0, "rank", 0)]),
        (1, [], [(0, "select", 1)]),
        (1, [], [(0, "select", 2)]),
        (2, [[0, 5]], [(0, "rank", 4), (0, "rank", 5), (1, "rank", 4), (1, "rank", 5)]),
        (2, [[0, 5]], [(1, "select", 1), (1, "select", 2), (1, "select", 3)]),
        (3, [[0, 5], [1, 1], [2, 5]], [(0, "rank", 10), (2, "rank", 5), (3, "select", 1), (3, "select", 2), (3, "select", 4), (1, "select", 1)]),
        (3, [[0, 7], [1, 7], [2, 7]], [(3, "rank", 6), (3, "rank", 7), (3, "select", 1), (3, "select", 3)]),
        (4, [[0, 0], [1, 0], [2, 0], [3, 0]], [(4, "rank", -1), (4, "rank", 0), (4, "select", 1)]),
        (2, [[0, 10**9], [1, 0]], [(2, "rank", 10**9), (2, "select", 2)]),
        (2, [[0, 0], [1, 0]], [(2, "select", 1), (2, "select", 2)]),
        (1, [[0, 5]], [(1, "rank", 4), (1, "rank", 5)]),
        (5, [[0, 3], [1, 1], [2, 3], [3, 2], [4, 1]], [(5, "rank", 1), (5, "rank", 2), (5, "rank", 3), (5, "select", 2), (5, "select", 4)]),
    ]
    tuples = [(n, list(updates), [list(q) for q in queries]) for n, updates, queries in edge]
    for _ in range(20):
        n = rng.randint(1, 5)
        m = rng.randint(0, 5)
        q = rng.randint(0, 5)
        updates = [[rng.randint(0, n - 1), rng.randint(0, 5)] for _ in range(m)]
        queries = []
        for _ in range(q):
            t = rng.randint(0, m)
            kind = rng.choice(["rank", "select"])
            if kind == "rank":
                arg = rng.randint(-1, 6)
            else:
                arg = rng.randint(0, n + 1)
            queries.append([t, kind, arg])
        tuples.append((n, updates, queries))
    return tuples

def gen_large(rng):
    n = 100000
    m = 100000
    q = 100000
    out = []
    for _ in range(3):
        updates = [[rng.randint(0, n - 1), rng.randint(0, 10**9)] for _ in range(m)]
        queries = []
        for _ in range(q):
            t = rng.randint(0, m)
            kind = rng.choice(["rank", "select"])
            if kind == "rank":
                arg = rng.randint(-1, 10**9 + 1)
            else:
                arg = rng.randint(0, n + 1)
            queries.append([t, kind, arg])
        out.append((n, updates, queries))
    return out
