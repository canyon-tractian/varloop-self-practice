import random

SPEC = '''
binary_lifting_xor_kth_leaf_in_grid(n, parent, edge_xor, root, queries)

Given a rooted tree with n nodes numbered 0..n-1, parent[i] is the parent of node i, parent[root] = -1, and edge_xor[i] is the xor label of the edge between i and parent[i] for i != root. edge_xor[root] is ignored. Children are visited in increasing node-index order. A leaf is a node with no children.

Queries are tuples (kind, node, k), where node is always valid and k is an integer. Return one answer per query, in the same order.

Kinds:
- ("ancestor", node, k): k >= 0. Return the index of the kth ancestor of node, where the 0th ancestor is node itself. If k exceeds depth(node), return -1.
- ("path_xor", node, k): k >= 0. Return the xor of edge_xor[i] for the k edges on the path from node upwards. k = 0 returns 0. If k exceeds depth(node), return None.
- ("kth_leaf", node, k): k >= 1. Return the index of the kth leaf in the subtree rooted at node, ordered by preorder traversal of that subtree. If k is larger than the number of leaves in that subtree, return -1.
- ("leaf_xor", node, k): k >= 1. Return the xor of edge_xor[i] for the edges on the path from node to the kth leaf in the subtree rooted at node. If k is invalid, return None.

Limits: 0 <= n <= 200000, 0 <= len(queries) <= 200000, 0 <= edge_xor[i] < 2^30, and k may be as large as n. A correct solution must handle the largest cases in about a second.

Worked example:
binary_lifting_xor_kth_leaf_in_grid(
    5,
    [-1, 0, 0, 1, 1],
    [0, 5, 3, 6, 9],
    0,
    [("ancestor", 4, 0), ("ancestor", 4, 1), ("ancestor", 4, 2), ("ancestor", 4, 3),
     ("path_xor", 4, 0), ("path_xor", 4, 1), ("path_xor", 4, 2), ("path_xor", 4, 3),
     ("kth_leaf", 0, 1), ("kth_leaf", 0, 2), ("kth_leaf", 0, 3), ("kth_leaf", 0, 4),
     ("leaf_xor", 0, 1), ("leaf_xor", 0, 2), ("leaf_xor", 0, 3), ("leaf_xor", 0, 4),
     ("kth_leaf", 1, 1), ("kth_leaf", 1, 2), ("leaf_xor", 1, 2)]
)
returns
[4, 1, 0, -1, 0, 9, 12, None, 3, 4, 2, -1, 3, 12, 3, None, 3, 4, 9]
'''

ENTRY = "binary_lifting_xor_kth_leaf_in_grid"


def brute(n, parent, edge_xor, root, queries):
    children = [[] for _ in range(n)]
    for i in range(n):
        if i != root:
            children[parent[i]].append(i)
    for c in children:
        c.sort()

    def subtree_order(u):
        res = [u]
        for v in children[u]:
            res.extend(subtree_order(v))
        return res

    subtree_orders = [subtree_order(u) for u in range(n)]
    subtree_leaves = [[u for u in subtree_orders[u] if not children[u]] for u in range(n)]

    def ancestor(u, k):
        cur = u
        for _ in range(k):
            if parent[cur] == -1:
                return -1
            cur = parent[cur]
        return cur

    def path_xor(u, k):
        cur = u
        acc = 0
        for _ in range(k):
            if parent[cur] == -1:
                return None
            acc ^= edge_xor[cur]
            cur = parent[cur]
        return acc

    def leaf_xor(u, k):
        leaves = subtree_leaves[u]
        if k < 1 or k > len(leaves):
            return None
        cur = leaves[k - 1]
        acc = 0
        while cur != u:
            acc ^= edge_xor[cur]
            cur = parent[cur]
        return acc

    answers = []
    for query in queries:
        kind, node, k = query
        if kind == "ancestor":
            answers.append(ancestor(node, k))
        elif kind == "path_xor":
            answers.append(path_xor(node, k))
        elif kind == "kth_leaf":
            leaves = subtree_leaves[node]
            if k < 1 or k > len(leaves):
                answers.append(-1)
            else:
                answers.append(leaves[k - 1])
        elif kind == "leaf_xor":
            answers.append(leaf_xor(node, k))
        else:
            raise ValueError("unknown query kind")
    return answers


def gen_small(rng):
    cases = [
        (0, [], [], -1, []),
        (1, [-1], [0], 0, [
            ("ancestor", 0, 0), ("ancestor", 0, 1),
            ("path_xor", 0, 0), ("path_xor", 0, 1),
            ("kth_leaf", 0, 1), ("kth_leaf", 0, 2),
            ("leaf_xor", 0, 1), ("leaf_xor", 0, 2),
        ]),
        (5, [-1, 0, 0, 1, 1], [0, 5, 3, 6, 9], 0, [
            ("ancestor", 4, 0), ("ancestor", 4, 1), ("ancestor", 4, 2), ("ancestor", 4, 3),
            ("path_xor", 4, 0), ("path_xor", 4, 1), ("path_xor", 4, 2), ("path_xor", 4, 3),
            ("kth_leaf", 0, 1), ("kth_leaf", 0, 2), ("kth_leaf", 0, 3), ("kth_leaf", 0, 4),
            ("leaf_xor", 0, 1), ("leaf_xor", 0, 2), ("leaf_xor", 0, 3), ("leaf_xor", 0, 4),
            ("kth_leaf", 1, 1), ("kth_leaf", 1, 2), ("leaf_xor", 1, 2),
        ]),
        (4, [-1, 0, 1, 2], [0, 1, 2, 4], 0, [
            ("ancestor", 3, 0), ("ancestor", 3, 1), ("ancestor", 3, 2), ("ancestor", 3, 3), ("ancestor", 3, 4),
            ("path_xor", 3, 0), ("path_xor", 3, 1), ("path_xor", 3, 2), ("path_xor", 3, 3), ("path_xor", 3, 4),
            ("kth_leaf", 0, 1), ("kth_leaf", 0, 2), ("leaf_xor", 0, 1), ("leaf_xor", 0, 2),
        ]),
        (5, [-1, 0, 0, 0, 0], [0, 7, 8, 9, 10], 0, [
            ("ancestor", 4, 0), ("ancestor", 4, 1), ("ancestor", 4, 2),
            ("path_xor", 4, 0), ("path_xor", 4, 1), ("path_xor", 4, 2),
            ("kth_leaf", 0, 1), ("kth_leaf", 0, 2), ("kth_leaf", 0, 3), ("kth_leaf", 0, 4), ("kth_leaf", 0, 5),
            ("leaf_xor", 0, 1), ("leaf_xor", 0, 4), ("leaf_xor", 0, 5),
        ]),
    ]

    for _ in range(30):
        n = rng.randint(1, 10)
        parent = [-1] * n
        edge = [0] * n
        for i in range(1, n):
            parent[i] = rng.randrange(i)
            edge[i] = rng.randrange(16)
        queries = []
        for _ in range(rng.randint(1, 8)):
            kind = rng.choice(["ancestor", "path_xor", "kth_leaf", "leaf_xor"])
            node = rng.randrange(n)
            if kind in ("ancestor", "path_xor"):
                k = rng.randint(0, 4)
            else:
                k = rng.randint(1, 4)
            queries.append((kind, node, k))
        cases.append((n, parent, edge, 0, queries))

    return cases


def gen_large(rng):
    cases = []

    n = 200000
    parent = [-1] * n
    edge = [0] * n
    for i in range(1, n):
        parent[i] = i - 1
        edge[i] = rng.randrange(2 ** 20)
    queries = []
    for _ in range(200000):
        kind = rng.choice(["ancestor", "path_xor", "kth_leaf", "leaf_xor"])
        node = rng.randrange(n)
        if kind in ("ancestor", "path_xor"):
            k = rng.randint(0, n)
        else:
            k = rng.randint(1, n)
        queries.append((kind, node, k))
    cases.append((n, parent, edge, 0, queries))

    n = 200000
    parent = [-1] * n
    edge = [0] * n
    for i in range(1, n):
        parent[i] = (i - 1) // 2
        edge[i] = rng.randrange(2 ** 20)
    queries = []
    for _ in range(200000):
        kind = rng.choice(["ancestor", "path_xor", "kth_leaf", "leaf_xor"])
        node = rng.randrange(n)
        if kind in ("ancestor", "path_xor"):
            k = rng.randint(0, n)
        else:
            k = rng.randint(1, n)
        queries.append((kind, node, k))
    cases.append((n, parent, edge, 0, queries))

    n = 200000
    parent = [0] * n
    edge = [0] * n
    parent[0] = -1
    for i in range(1, n):
        edge[i] = rng.randrange(2 ** 20)
    queries = []
    for _ in range(200000):
        kind = rng.choice(["ancestor", "path_xor", "kth_leaf", "leaf_xor"])
        node = rng.randrange(n)
        if kind in ("ancestor", "path_xor"):
            k = rng.randint(0, n)
        else:
            k = rng.randint(1, n)
        queries.append((kind, node, k))
    cases.append((n, parent, edge, 0, queries))

    return cases
