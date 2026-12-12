import random

SPEC = '''
tree_reroot_xor_minimize_cost

Signature:
    tree_reroot_xor_minimize_cost(n, edges, budget)

Input:
    n: int, number of nodes, 1 <= n <= 2500. Nodes are labeled 0..n-1.
    edges: list of (u, v, w), where u and v are node labels and w is a nonnegative integer edge label.
           The graph is a connected tree with n-1 edges.
    budget: int, 0 <= budget <= n.

Definitions:
    For a chosen root r, the path label p_r(v) is the xor of the labels of the edges on the unique path from r to v.
    Choose exactly budget nodes S (if budget == 0, S is empty) to pay their path labels.
    The cost of (r, S) is sum_{v in S} p_r(v).
    The answer is the minimum over all choices of root r and all choices of S of size budget of the cost.

Return:
    int: the minimum possible cost.

Limits:
    n may be as large as 2500, edge labels may be up to 2^20, and budget may be as large as n.
    A correct solution must handle the largest inputs in about a second.

Worked example:
    n = 3
    edges = [(0, 1, 5), (1, 2, 3)]
    budget = 2
    Choosing root 1 gives path labels p(1)=0, p(0)=5, p(2)=3.
    Choosing S={1, 2} costs 0 + 3 = 3, and no root gives a smaller cost.
    Return 3.
'''

ENTRY = "tree_reroot_xor_minimize_cost"


def brute(n, edges, budget):
    if budget == 0:
        return 0
    adj = [[] for _ in range(n)]
    for u, v, w in edges:
        adj[u].append((v, w))
        adj[v].append((u, w))

    best = None
    for root in range(n):
        p = [0] * n
        stack = [(root, -1, 0)]
        while stack:
            u, parent, acc = stack.pop()
            p[u] = acc
            for v, w in adj[u]:
                if v == parent:
                    continue
                stack.append((v, u, acc ^ w))
        vals = sorted(p)
        cost = sum(vals[:budget])
        if best is None or cost < best:
            best = cost
    return best


def _random_tree(rng, n):
    edges = []
    for i in range(1, n):
        parent = rng.randrange(i)
        w = rng.randrange(0, 64)
        edges.append((parent, i, w))
    return edges


def gen_small(rng):
    tuples = [
        (1, [], 0),
        (1, [], 1),
        (2, [(0, 1, 7)], 0),
        (2, [(0, 1, 7)], 1),
        (2, [(0, 1, 7)], 2),
        (3, [(0, 1, 5), (1, 2, 3)], 2),
        (3, [(0, 1, 0), (1, 2, 0)], 2),
        (3, [(0, 1, 1), (1, 2, 1)], 2),
        (4, [(0, 1, 2), (0, 2, 4), (0, 3, 8)], 2),
        (4, [(0, 1, 2), (0, 2, 4), (0, 3, 8)], 3),
        (4, [(0, 1, 2), (0, 2, 4), (0, 3, 8)], 4),
        (4, [(0, 1, 9), (1, 2, 9), (2, 3, 9)], 2),
        (5, [(0, 1, 1), (1, 2, 2), (2, 3, 3), (3, 4, 4)], 3),
        (5, [(0, 1, 1), (0, 2, 2), (0, 3, 3), (0, 4, 4)], 2),
        (5, [(0, 1, 1), (1, 2, 2), (1, 3, 3), (2, 4, 4)], 3),
        (6, [(0, 1, 5), (1, 2, 5), (2, 3, 5), (3, 4, 5), (4, 5, 5)], 6),
        (6, [(0, 1, 0), (1, 2, 0), (2, 3, 0), (3, 4, 0), (4, 5, 0)], 6),
        (6, [(0, 1, 15), (1, 2, 15), (2, 3, 15), (3, 4, 15), (4, 5, 15)], 6),
        (7, [(0, 1, 1), (1, 2, 2), (2, 3, 4), (3, 4, 8), (4, 5, 16), (5, 6, 32)], 7),
        (7, [(0, 1, 1), (0, 2, 2), (0, 3, 4), (0, 4, 8), (0, 5, 16), (0, 6, 32)], 7),
        (7, [(0, 1, 3), (1, 2, 3), (2, 3, 3), (3, 4, 3), (4, 5, 3), (5, 6, 3)], 4),
        (7, [(0, 1, 1), (0, 2, 2), (1, 3, 4), (2, 4, 8), (3, 5, 16), (4, 6, 32)], 5),
    ]
    while len(tuples) < 32:
        n = rng.randint(2, 6)
        edges = _random_tree(rng, n)
        budget = rng.randint(0, n)
        tuples.append((n, edges, budget))
    return tuples


def gen_large(rng):
    result = []
    for _ in range(3):
        n = 2500
        edges = _random_tree(rng, n)
        # Make labels closer to the stated upper range.
        edges = [(u, v, rng.randrange(0, 2 ** 20)) for u, v, _ in edges]
        result.append((n, edges, n))
    return result
