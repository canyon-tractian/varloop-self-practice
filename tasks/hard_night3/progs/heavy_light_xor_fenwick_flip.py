import random

SPEC = '''
heavy_light_xor_fenwick_flip(n, parent, values, operations) -> list[int]

You are given a rooted tree with nodes 1..n. parent[i] is the parent of i, and parent[1] is 0. values is a list of length n+1; values[0] is ignored and values[i] is the initial xor bit of node i.

Operations are applied in order:
- ("flip", u): toggle values[v] for every node v in the subtree of u, including u.
- ("query", u, v): append the xor of values[x] over every node x on the simple path between u and v to the answer list.

Return the list of answers for query operations, in the order they were given.

Rules:
- 1 <= n <= 200000.
- parent forms a rooted tree rooted at 1.
- values[i] is 0 or 1.
- 1 <= len(operations) <= 200000.
- Every flip and query argument is a valid node.
- The solution must handle the largest sizes in about a second.

Worked example:
n = 3
parent = [0, 1, 1]
values = [0, 1, 1]
operations = [("flip", 1), ("query", 2, 3), ("query", 1, 2)]
After the flip, values become [1, 0, 0]. The path 2-1-3 has xor 0 xor 1 xor 0 = 1, and the path 1-2 has xor 1 xor 0 = 1.
Return [1, 1].
'''

ENTRY = "heavy_light_xor_fenwick_flip"


def _children(n, parent):
    ch = [[] for _ in range(n + 1)]
    for i in range(2, n + 1):
        ch[parent[i]].append(i)
    return ch


def _depths(n, ch):
    depth = [0] * (n + 1)
    stack = [1]
    while stack:
        u = stack.pop()
        for v in ch[u]:
            depth[v] = depth[u] + 1
            stack.append(v)
    return depth


def _lca(u, v, parent, depth):
    while depth[u] > depth[v]:
        u = parent[u]
    while depth[v] > depth[u]:
        v = parent[v]
    while u != v:
        u = parent[u]
        v = parent[v]
    return u


def _path_nodes(u, v, parent, depth):
    l = _lca(u, v, parent, depth)
    path = []
    x = u
    while x != l:
        path.append(x)
        x = parent[x]
    path.append(l)
    x = v
    while x != l:
        path.append(x)
        x = parent[x]
    return path


def _subtree_nodes(u, ch):
    res = []
    stack = [u]
    while stack:
        x = stack.pop()
        res.append(x)
        stack.extend(ch[x])
    return res


def brute(n, parent, values, operations):
    cur = list(values)
    ch = _children(n, parent)
    depth = _depths(n, ch)
    answers = []
    for op in operations:
        if op[0] == "flip":
            u = op[1]
            for x in _subtree_nodes(u, ch):
                cur[x] ^= 1
        else:
            _, u, v = op
            x = 0
            for node in _path_nodes(u, v, parent, depth):
                x ^= cur[node]
            answers.append(x)
    return answers


def gen_small(rng):
    tuples = [
        (1, [0], [0], []),
        (1, [0], [1], [("query", 1, 1)]),
        (2, [0, 1], [0, 1], [("query", 1, 2)]),
        (2, [0, 1], [1, 1], [("query", 1, 2)]),
        (3, [0, 1, 1], [0, 1, 1], [("flip", 1), ("query", 2, 3)]),
        (3, [0, 1, 1], [1, 1, 1], [("flip", 2), ("query", 1, 3)]),
        (4, [0, 1, 2, 2], [1, 0, 1, 0], [("flip", 2), ("query", 1, 4)]),
        (5, [0, 1, 1, 2, 2], [0, 1, 0, 1, 1], [("query", 4, 5)]),
        (5, [0, 1, 1, 2, 2], [0, 1, 0, 1, 1], [("flip", 2), ("query", 4, 5)]),
        (6, [0, 1, 2, 3, 4, 5], [1, 1, 1, 1, 1, 1], [("flip", 1), ("query", 1, 6)]),
        (6, [0, 1, 2, 3, 4, 5], [1, 1, 1, 1, 1, 1], [("flip", 3), ("query", 1, 6)]),
    ]
    while len(tuples) < 30:
        n = rng.randint(1, 6)
        parent = [0] * (n + 1)
        for i in range(2, n + 1):
            parent[i] = rng.randint(1, i - 1)
        values = [0] + [rng.randint(0, 1) for _ in range(n)]
        ops = []
        for _ in range(rng.randint(0, 8)):
            if rng.random() < 0.5:
                ops.append(("flip", rng.randint(1, n)))
            else:
                ops.append(("query", rng.randint(1, n), rng.randint(1, n)))
        tuples.append((n, parent, values, ops))
    return tuples


def _make_large(rng, n, m):
    parent = [0] * (n + 1)
    for i in range(2, n + 1):
        parent[i] = rng.randint(1, i - 1)
    values = [0] + [rng.randint(0, 1) for _ in range(n)]
    ops = []
    for _ in range(m):
        if rng.random() < 0.45:
            ops.append(("flip", rng.randint(1, n)))
        else:
            ops.append(("query", rng.randint(1, n), rng.randint(1, n)))
    return (n, parent, values, ops)


def gen_large(rng):
    return [
        _make_large(rng, 200000, 200000),
        _make_large(rng, 200000, 150000),
        _make_large(rng, 200000, 200000),
    ]
