import random

SPEC = '''
Implement prefix_suffix_xor_rank_batch(a, labels, queries).

Inputs:
- a: list of n integers, each 0 <= a[i] < 2^30.
- labels: list of n integers, each 0 or 1.
- queries: list of query tuples.

Definitions:
- prefix xor P[i] = a[0] xor a[1] xor ... xor a[i].
- labeled positions are i with labels[i] == 1.
- V is the multiset { P[i] : labels[i] == 1 }.

Query semantics:
- ("rank", x): return the number of v in V with v < x.
- ("count", x): return the number of v in V with v == x.
- ("select", k): return the kth smallest value in V, 1-based. If k is not a positive integer or k > len(V), return None.
- Any other query returns None.

Return:
- A list with one answer per query, in the same order as queries.

Limits:
- 0 <= n <= 200000.
- 0 <= len(queries) <= 200000.
- 0 <= x <= 2^31.
- The solution must handle the largest sizes in about a second.

Worked example:
a = [1, 2, 3]
labels = [1, 0, 1]
queries = [("rank", 3), ("select", 1), ("count", 1), ("select", 3)]

P = [1, 3, 0]. Labeled positions are 0 and 2, so V = [1, 0].
Answers: rank(3) = 2, select(1) = 0, count(1) = 1, select(3) = None.
Return [2, 0, 1, None].
'''

ENTRY = "prefix_suffix_xor_rank_batch"


def brute(a, labels, queries):
    n = len(a)
    pref = []
    acc = 0
    for v in a:
        acc ^= v
        pref.append(acc)

    vals = [pref[i] for i in range(n) if labels[i] == 1]
    out = []
    for q in queries:
        if not q:
            out.append(None)
            continue
        kind = q[0]
        if kind == "rank":
            x = q[1]
            out.append(sum(1 for v in vals if v < x))
        elif kind == "count":
            x = q[1]
            out.append(sum(1 for v in vals if v == x))
        elif kind == "select":
            k = q[1]
            if not isinstance(k, int) or k < 1 or k > len(vals):
                out.append(None)
            else:
                out.append(sorted(vals)[k - 1])
        else:
            out.append(None)
    return out


def gen_small(rng):
    cases = [
        ([], [], []),
        ([], [], [("rank", 5), ("select", 1), ("count", 0)]),
        ([0], [1], [("select", 1), ("rank", 1), ("count", 0)]),
        ([5], [1], [("rank", 5), ("rank", 6), ("select", 1), ("count", 5)]),
        ([7, 7], [1, 1], [("select", 1), ("select", 2), ("count", 0), ("rank", 1)]),
        ([1, 2, 3], [1, 0, 1], [("rank", 3), ("select", 1), ("count", 1), ("select", 3)]),
        ([2**30 - 1, 2**30 - 1, 2**30 - 1], [1, 1, 1], [("select", 1), ("select", 2), ("select", 3), ("rank", 2**30)]),
        ([0, 0, 0, 0, 0], [1, 1, 1, 1, 1], [("select", 1), ("select", 5), ("rank", 1), ("count", 0)]),
        ([1, 1, 1, 1], [1, 0, 1, 0], [("rank", 2), ("select", 1), ("select", 2), ("count", 1)]),
        ([3, 6, 5], [0, 1, 1], [("rank", 4), ("select", 1), ("select", 2), ("count", 0)]),
        ([9, 9], [0, 0], [("rank", 10), ("select", 1), ("count", 9)]),
        ([5], [1], [("rank", 0), ("count", 0), ("select", 1)]),
    ]

    while len(cases) < 30:
        n = rng.randint(0, 6)
        a = [rng.randint(0, 7) for _ in range(n)]
        labels = [rng.randint(0, 1) for _ in range(n)]
        qn = rng.randint(0, 5)
        queries = []
        for _ in range(qn):
            kind = rng.choice(["rank", "count", "select"])
            if kind == "select":
                k = rng.randint(-1, 3)
                queries.append((kind, k))
            else:
                x = rng.randint(0, 8)
                queries.append((kind, x))
        cases.append((a, labels, queries))

    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        a = [rng.getrandbits(30) for _ in range(n)]
        labels = [1 if rng.random() < 0.5 else 0 for _ in range(n)]
        labels[0] = 1
        cnt = sum(labels)

        qn = 200000
        queries = []
        for _ in range(qn):
            r = rng.random()
            if r < 0.4:
                queries.append(("rank", rng.getrandbits(31)))
            elif r < 0.7:
                queries.append(("count", rng.getrandbits(30)))
            else:
                k = rng.randint(1, cnt) if cnt > 0 else 1
                queries.append(("select", k))

        cases.append((a, labels, queries))
    return cases
