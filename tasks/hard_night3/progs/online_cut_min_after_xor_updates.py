import itertools
import random

SPEC = '''
online_cut_min_after_xor_updates(n, edges, initial_labels, queries)

You are given a simple undirected graph G=(V,E) with n vertices (0..n-1) and m edges. Each vertex has a binary label x_i initially given by initial_labels. The redundant binary array is r = [x_0, x_0, x_1, x_1, ..., x_{n-1}, x_{n-1}]; its xor parity is always 0 and is maintained by the updates. The weight of edge (u,v) is w_{u,v}=x_u xor x_v (1 if the endpoints differ, else 0).

Queries are processed in order. A query ("flip", i) toggles x_i (x_i ^= 1). A query ("cut",) asks for the minimum edge cut: over all partitions of V into two nonempty sets S and V\\S, compute the sum of w_{u,v} over edges with exactly one endpoint in S; return the minimum such sum. If n<2, return -1 for ("cut",). Flips produce no output. The function returns a list of integers, one per ("cut",) query, in query order.

Limits: 0<=n<=30, 0<=m<=435, 0<=len(queries)<=40, labels are 0/1, edges are simple and unordered. Brute force over partitions is far too slow for the largest inputs; a good solution must finish all three large test cases in about one second.

Worked example: n=2, edges=[(0,1)], initial_labels=[0,1], queries=[("cut",), ("flip",0), ("cut",)]. Initially w_01=1, so the only partition has cost 1, answer 1. After flipping vertex 0, x_0=1 and w_01=0, answer 0. Return [1,0].
'''

ENTRY = "online_cut_min_after_xor_updates"

def brute(n, edges, initial_labels, queries):
    x = list(initial_labels)
    answers = []
    for op in queries:
        if op[0] == "flip":
            i = op[1]
            x[i] ^= 1
        elif op[0] == "cut":
            answers.append(_brute_min_cut(n, edges, x))
    return answers

def _brute_min_cut(n, edges, x):
    if n < 2:
        return -1
    full = (1 << n) - 1
    best = None
    for mask in range(1, 1 << n):
        if not (mask & 1):
            continue
        if mask == full:
            continue
        cost = 0
        for u, v in edges:
            if (((mask >> u) & 1) != ((mask >> v) & 1)) and (x[u] != x[v]):
                cost += 1
        if best is None or cost < best:
            best = cost
    return best

def gen_small(rng):
    cases = [
        (0, [], [], [("cut",)]),
        (1, [], [1], [("cut",)]),
        (2, [], [0, 1], [("cut",)]),
        (2, [(0, 1)], [0, 0], [("cut",)]),
        (2, [(0, 1)], [0, 1], [("cut",)]),
        (2, [(0, 1)], [1, 1], [("cut",)]),
        (3, [], [0, 1, 1], [("cut",)]),
        (3, [(0, 1), (1, 2)], [1, 1, 1], [("cut",)]),
        (3, [(0, 1), (1, 2), (0, 2)], [0, 1, 0], [("cut",)]),
        (3, [(0, 1), (1, 2), (0, 2)], [1, 1, 1], [("cut",)]),
        (4, [(0, 1), (1, 2), (2, 3), (0, 2)], [1, 0, 1, 0], [("flip", 0), ("cut",)]),
        (4, [(0, 1), (1, 2), (2, 3), (0, 2)], [0, 0, 0, 0], [("cut",)]),
        (4, [(0, 1), (1, 2), (2, 3), (0, 2)], [1, 1, 1, 1], [("cut",)]),
        (5, list(itertools.combinations(range(5), 2)), [0, 1, 0, 1, 0], [("cut",)]),
        (5, list(itertools.combinations(range(5), 2)), [1, 1, 1, 1, 1], [("cut",)]),
        (5, list(itertools.combinations(range(5), 2)), [0, 0, 0, 0, 0], [("cut",)]),
        (4, [(0, 1), (1, 2), (2, 3), (0, 3)], [0, 1, 0, 1], [("flip", 1), ("flip", 3), ("cut",)]),
        (6, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (0, 5)], [1, 0, 1, 0, 1, 0], [("cut",)]),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 5)
        all_pairs = list(itertools.combinations(range(n), 2))
        k = rng.randint(0, min(6, len(all_pairs)))
        edges = list(rng.sample(all_pairs, k))
        labels = [rng.randint(0, 1) for _ in range(n)]
        queries = []
        for _ in range(rng.randint(0, 4)):
            if n > 0 and rng.random() < 0.5:
                queries.append(("flip", rng.randrange(n)))
            else:
                queries.append(("cut",))
        cases.append((n, edges, labels, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 30
        all_pairs = list(itertools.combinations(range(n), 2))
        edges = list(rng.sample(all_pairs, 400))
        labels = [rng.randint(0, 1) for _ in range(n)]
        queries = []
        for i in range(20):
            queries.append(("flip", rng.randrange(n)))
            if i % 2 == 1:
                queries.append(("cut",))
        queries.append(("cut",))
        queries.append(("cut",))
        cases.append((n, edges, labels, queries))
    return cases
