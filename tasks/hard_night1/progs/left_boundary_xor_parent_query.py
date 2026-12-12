SPEC = '''Left boundary XOR parent query.

Given a rooted tree with n nodes numbered 0..n-1 and root 0. parent[i] is the parent of node i for i >= 1, and parent[0] is -1. Children of a node are ordered by increasing node number. A node j is a left-boundary node if j has a parent and j is the smallest-numbered child of parent(j). The root is never a left-boundary node.

For each query node i, compute xor_left_boundary_parent(i) as the XOR of values[j] over all nodes j on the path from i up to the root, inclusive of i, such that j is a left-boundary node. Return a list of these XORs in the same order as queries.

Signature: left_boundary_xor_parent_query(n, parent, values, queries) -> list of int.

Rules:
- 1 <= n <= 200000.
- 0 <= len(queries) <= 200000.
- parent is a valid rooted-tree parent array: parent[0] == -1, 0 <= parent[i] < i for i >= 1, and every node is reachable from 0.
- 0 <= values[i] < 2^20.
- queries contains valid node indices.
- The solution must handle the largest sizes in about one second.

Worked example:
n = 5
parent = [-1, 0, 0, 1, 1]
values = [1, 2, 4, 8, 16]
queries = [4, 3, 2, 0]

Children: node 0 has children 1 and 2, so node 1 is left-boundary. Node 1 has children 3 and 4, so node 3 is left-boundary. Node 2 has no children.
- query 4: path 4 -> 1 -> 0; left-boundary nodes: 1; XOR = values[1] = 2.
- query 3: path 3 -> 1 -> 0; left-boundary nodes: 3 and 1; XOR = values[3] ^ values[1] = 8 ^ 2 = 10.
- query 2: path 2 -> 0; node 2 is not left-boundary; XOR = 0.
- query 0: path 0; root is not left-boundary; XOR = 0.

Return [2, 10, 0, 0].'''

ENTRY = "left_boundary_xor_parent_query"

def brute(n, parent, values, queries):
    children = [[] for _ in range(n)]
    for i in range(1, n):
        children[parent[i]].append(i)
    left_child = [-1] * n
    for p in range(n):
        if children[p]:
            left_child[p] = min(children[p])
    result = []
    for q in queries:
        cur = q
        acc = 0
        while cur != -1:
            p = parent[cur]
            if p != -1 and left_child[p] == cur:
                acc ^= values[cur]
            cur = p
        result.append(acc)
    return result

def gen_small(rng):
    cases = [
        (1, [-1], [0], [0]),
        (1, [-1], [1048575], [0]),
        (2, [-1, 0], [1, 2], [1]),
        (3, [-1, 0, 0], [5, 6, 7], [1, 2, 0]),
        (4, [-1, 0, 1, 1], [1, 2, 3, 4], [3, 2, 1, 0]),
        (5, [-1, 0, 0, 1, 1], [1, 2, 4, 8, 16], [4, 3, 2, 0]),
        (4, [-1, 0, 0, 2], [9, 8, 7, 6], [3, 2, 1, 0]),
        (6, [-1, 0, 1, 2, 3, 4], [1, 2, 3, 4, 5, 6], [5, 4, 3, 2, 1, 0]),
        (5, [-1, 0, 0, 0, 0], [0, 0, 0, 0, 0], [1, 2, 3, 4]),
        (5, [-1, 0, 0, 1, 1], [1048575, 1048575, 0, 1, 2], [3, 4, 1, 0]),
        (4, [-1, 0, 1, 1], [3, 3, 3, 3], [3, 2, 1, 0]),
        (3, [-1, 0, 0], [1, 2, 3], []),
        (2, [-1, 0], [7, 7], [1, 1, 1]),
        (7, [-1, 0, 0, 0, 0, 0, 0], [1, 2, 3, 4, 5, 6, 7], [6, 5, 4, 3, 2, 1, 0]),
        (6, [-1, 0, 1, 2, 3, 3], [1, 2, 3, 4, 5, 6], [5, 4, 3, 2, 1, 0]),
        (6, [-1, 0, 0, 3, 3, 4], [2, 4, 6, 8, 10, 12], [5, 4, 3, 2, 1, 0]),
    ]
    while len(cases) < 30:
        n = rng.randint(1, 7)
        parent = [-1] + [rng.randint(0, i - 1) for i in range(1, n)]
        values = [rng.randint(0, 15) for _ in range(n)]
        queries = [rng.randrange(n) for _ in range(rng.randint(0, 4))]
        cases.append((n, parent, values, queries))
    return cases

def gen_large(rng):
    n = 200000
    parent = [-1] + list(range(n - 1))
    cases = []
    for _ in range(3):
        values = [rng.randint(0, 1048575) for _ in range(n)]
        queries = list(range(n))
        cases.append((n, parent.copy(), values, queries))
    return cases
