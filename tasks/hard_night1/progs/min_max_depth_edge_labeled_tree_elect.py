import itertools

SPEC = '''
min_max_depth_edge_labeled_tree_elect(n, children, K)

You are given a rooted tree with nodes 0, 1, ..., n-1. Node 0 is the root. children[v] lists the children of node v in left-to-right order. Every node is reachable from node 0 and the graph is a tree.

Assign an integer edge length w(v, u) to every edge from parent v to child u, where 1 <= w(v, u) <= K.

For a node v, define subtree_size(v) as the number of nodes reachable from v including v. For each node v with children ch, let M be the maximum subtree_size(u) over u in ch. For every child u in ch with subtree_size(u) == M, require that w(v, u) >= w(v, x) for every child x in ch. In words, every child attaining the largest subtree size at v must receive an edge length at least as large as the edge length received by any other child of v.

Consider all root-to-leaf paths. The path length is the sum of the edge lengths on that path. Return the minimum possible value of the maximum root-to-leaf path length over all valid assignments of edge lengths.

Input size limits: 1 <= n <= 3000, 1 <= K <= 3. The solution must handle the largest sizes in about a second.

Worked example:
min_max_depth_edge_labeled_tree_elect(4, [[1, 2], [3], [], []], 2)
returns 2.
Here subtree sizes are size(3)=1, size(2)=1, size(1)=2, size(0)=4. At node 0, child 1 has the larger subtree size, so w(0,1) >= w(0,2). The path 0-1-3 has length w(0,1)+w(1,3) >= 2, and the assignment w(0,1)=w(0,2)=w(1,3)=1 achieves maximum path length 2.
'''

ENTRY = "min_max_depth_edge_labeled_tree_elect"

def brute(n, children, K):
    children = [list(map(int, ch)) for ch in children]

    size = [0] * n

    def calc_size(v):
        total = 1
        for u in children[v]:
            total += calc_size(u)
        size[v] = total
        return total

    calc_size(0)

    edges = [(v, u) for v in range(n) for u in children[v]]
    best = None

    for vals in itertools.product(range(1, K + 1), repeat=len(edges)):
        w = dict(zip(edges, vals))
        valid = True
        for v in range(n):
            ch = children[v]
            if not ch:
                continue
            m = max(size[u] for u in ch)
            for u in ch:
                if size[u] == m:
                    for x in ch:
                        if w[(v, u)] < w[(v, x)]:
                            valid = False
                            break
                if not valid:
                    break
            if not valid:
                break
        if not valid:
            continue

        def max_path(v, acc):
            if not children[v]:
                return acc
            return max(max_path(u, acc + w[(v, u)]) for u in children[v])

        value = max_path(0, 0)
        if best is None or value < best:
            best = value

    return best

def gen_small(rng):
    tuples = [
        (1, [[]], 2),
        (2, [[1], []], 1),
        (2, [[1], []], 2),
        (2, [[1], []], 3),
        (3, [[1, 2], [], []], 2),
        (3, [[1], [2], []], 2),
        (4, [[1, 2], [3], [], []], 2),
        (4, [[1, 2], [3], [], []], 1),
        (4, [[1, 2], [3], [], []], 3),
        (5, [[1, 2, 3], [], [], [], []], 2),
        (5, [[1, 2], [3, 4], [], [], []], 2),
        (5, [[1, 2], [3], [4], [], []], 2),
        (5, [[1, 2], [3], [4], [], []], 3),
        (6, [[1, 2], [3, 4], [5], [], [], []], 2),
        (6, [[1, 2], [3, 4], [5], [], [], []], 3),
        (6, [[1, 2], [3, 4], [5], [], [], []], 1),
        (6, [[1, 2, 3], [4], [5], [], [], []], 2),
        (6, [[1, 2, 3], [4], [5], [], [], []], 1),
        (6, [[1, 2], [3], [4], [5], [], []], 2),
        (6, [[1, 2], [3], [4], [5], [], []], 3),
        (6, [[1, 2, 3], [4], [5], [], [], []], 3),
    ]

    for _ in range(30):
        n = rng.randint(1, 6)
        children = [[] for _ in range(n)]
        for v in range(1, n):
            parent = rng.randrange(v)
            children[parent].append(v)
        K = rng.choice([1, 2, 3])
        tuples.append((n, children, K))

    return tuples

def gen_large(rng):
    n = 3000

    path = [[] for _ in range(n)]
    for i in range(n - 1):
        path[i].append(i + 1)

    star = [[] for _ in range(n)]
    star[0] = list(range(1, n))

    broom = [[] for _ in range(n)]
    broom[0] = [1]
    broom[1] = list(range(2, n))

    return [
        (n, path, 2),
        (n, star, 2),
        (n, broom, 2),
    ]
