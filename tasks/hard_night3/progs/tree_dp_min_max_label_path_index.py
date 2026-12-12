SPEC = '''
tree_dp_min_max_label_path_index(n, parent, edge_labels, node_labels, queries)

Given a rooted tree with nodes 0..n-1 rooted at 0, compute for each query node v the minimum possible maximum label on any path from v to a leaf.

Definitions:
- parent[0] = -1. For i >= 1, parent[i] is the parent of i, and parent[i] != i. The parent array defines a rooted tree.
- edge_labels[i] = (a_i, b_i) for i >= 1, the two possible labels for the edge between parent[i] and i. edge_labels[0] is unused and is (0, 0).
- node_labels[i] is the fixed label of node i.
- For a path from v to a leaf, every edge on the path may be assigned either of its two possible labels. The label of the path is the maximum of:
  - node_labels[u] for every node u on the path, and
  - the chosen label of every edge on the path.
- The answer for v is the minimum possible label of any path from v to a leaf.
- Return a list of integers, one answer per query, in the same order as queries. Duplicate query nodes may appear and must produce repeated answers.

Rules:
- n >= 1.
- 0 <= a_i <= b_i <= 2*10^9 for every edge i >= 1.
- 0 <= node_labels[i] <= 10^9.
- queries is a list of node indices.
- A leaf has answer node_labels[leaf].
- Input size limits: n <= 20000, len(queries) <= 20000, and labels are nonnegative integers. A solution must handle the largest inputs in about one second.

Example:
tree_dp_min_max_label_path_index(
    3,
    [-1, 0, 1],
    [(0, 0), (2, 5), (1, 4)],
    [0, 0, 0],
    [2, 1, 0]
)
returns [0, 1, 2].
'''

ENTRY = "tree_dp_min_max_label_path_index"

def brute(n, parent, edge_labels, node_labels, queries):
    children = [[] for _ in range(n)]
    for i in range(1, n):
        children[parent[i]].append(i)

    def best(v):
        if not children[v]:
            return node_labels[v]
        ans = None
        for u in children[v]:
            a, b = edge_labels[u]
            for lab in (a, b):
                val = max(node_labels[v], lab, best(u))
                if ans is None or val < ans:
                    ans = val
        return ans

    return [best(q) for q in queries]

def gen_small(rng):
    tuples = [
        (1, [-1], [(0, 0)], [7], [0]),
        (2, [-1, 0], [(0, 0), (5, 9)], [3, 4], [1, 0, 1]),
        (4, [-1, 0, 1, 2], [(0, 0), (2, 5), (1, 4), (3, 3)], [0, 0, 0, 0], [3, 2, 1, 0]),
        (5, [-1, 0, 0, 0, 0], [(0, 0), (1, 2), (3, 3), (0, 4), (2, 2)], [1, 0, 2, 0, 1], [1, 2, 3, 4, 0]),
        (6, [-1, 0, 1, 2, 3, 4], [(0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0)], [0, 0, 0, 0, 0, 0], [5, 4, 3, 2, 1, 0]),
        (6, [-1, 0, 0, 1, 1, 2], [(0, 0), (5, 5), (5, 5), (5, 5), (5, 5), (5, 5)], [5, 5, 5, 5, 5, 5], [5, 4, 3, 2, 1, 0]),
        (5, [-1, 0, 0, 1, 2], [(0, 0), (2, 2), (2, 2), (2, 2), (2, 2)], [2, 2, 2, 2, 2], [4, 3, 2, 1, 0]),
    ]

    while len(tuples) < 25:
        n = rng.randint(1, 7)
        parent = [-1] * n
        for i in range(1, n):
            parent[i] = rng.randrange(i)
        edge_labels = [(0, 0)] * n
        for i in range(1, n):
            a = rng.randint(0, 3)
            b = a + rng.randint(0, 2)
            edge_labels[i] = (a, b)
        node_labels = [rng.randint(0, 3) for _ in range(n)]
        k = rng.randint(1, n)
        queries = [rng.randrange(n) for _ in range(k)]
        tuples.append((n, parent, edge_labels, node_labels, queries))

    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 20000
        parent = [-1] * n
        for i in range(1, n):
            parent[i] = rng.randrange(i)
        edge_labels = [(0, 0)] * n
        for i in range(1, n):
            a = rng.randint(0, 10 ** 9)
            b = a + rng.randint(0, 10 ** 9)
            edge_labels[i] = (a, b)
        node_labels = [rng.randint(0, 10 ** 9) for _ in range(n)]
        queries = [rng.randrange(n) for _ in range(20000)]
        tuples.append((n, parent, edge_labels, node_labels, queries))
    return tuples
