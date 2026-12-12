import random
import math
import itertools

SPEC = '''
tree_path_gcd_weight_cover_cost(n, parent, edge_weight, node_digit, node_limit, marked)

Rooted tree: nodes 0..n-1, root 0. parent[0] == -1 and parent[i] < i for i > 0.
edge_weight[i] is the cost of the edge parent[i]-i; edge_weight[0] is unused.
node_digit[i] is a digit 0..9. node_limit[i] is 0..9. Node i is usable iff node_digit[i] <= node_limit[i].
marked[i] says node i must be covered.

A root-to-leaf path is a path from node 0 to a leaf (a node with no children).
A path is valid iff every node on it is usable.
The cost of a valid path is:
    sum(edge_weight[i] for i on the path, excluding node 0)
    + gcd(node_digit[i] for i on the path)
where gcd of an empty list would be 0 and math.gcd(0, x) == x.

Choose a set of root-to-leaf paths, one per chosen leaf, minimizing the sum of their costs, such that every marked node lies on at least one chosen path.
Return the minimum total cost as an int. Return -1 if no such set exists.

Input limits: 0 <= n <= 2000; node_digit and node_limit are 0..9; edge_weight are positive ints; marked is bool. A good solution must handle n = 2000 in about one second.

Worked example:
n=3, parent=[-1,0,0], edge_weight=[0,2,3], node_digit=[6,9,4], node_limit=[9,9,9], marked=[False,True,True].
Path to leaf 1: nodes [0,1], cost 2 + gcd(6,9)=2+3=5.
Path to leaf 2: nodes [0,2], cost 3 + gcd(6,4)=3+2=5.
Both marked nodes are covered only by choosing both paths, so the answer is 5+5=10.
'''

ENTRY = "tree_path_gcd_weight_cover_cost"

def brute(n, parent, edge_weight, node_digit, node_limit, marked):
    if n == 0:
        return 0
    children = [[] for _ in range(n)]
    for i in range(1, n):
        children[parent[i]].append(i)
    leaves = [i for i in range(n) if not children[i]]
    usable = [node_digit[i] <= node_limit[i] for i in range(n)]
    for i in range(n):
        if marked[i] and not usable[i]:
            return -1

    paths = []
    for leaf in leaves:
        nodes = []
        cur = leaf
        while cur != -1:
            nodes.append(cur)
            cur = parent[cur]
        nodes.reverse()
        if not all(usable[i] for i in nodes):
            continue
        g = 0
        for i in nodes:
            g = math.gcd(g, node_digit[i])
        cost = sum(edge_weight[i] for i in nodes[1:]) + g
        paths.append((nodes, cost))

    marked_set = {i for i in range(n) if marked[i]}
    best = None
    for r in range(0, len(paths) + 1):
        for combo in itertools.combinations(paths, r):
            covered = set()
            total = 0
            for nodes, cost in combo:
                covered.update(nodes)
                total += cost
            if marked_set <= covered:
                if best is None or total < best:
                    best = total
    return best if best is not None else -1

def gen_small(rng):
    cases = [
        (0, [], [], [], [], []),
        (1, [-1], [0], [5], [9], [False]),
        (1, [-1], [0], [5], [9], [True]),
        (1, [-1], [0], [0], [0], [True]),
        (1, [-1], [0], [5], [3], [True]),
        (2, [-1, 0], [0, 2], [6, 9], [9, 9], [False, True]),
        (2, [-1, 0], [0, 2], [6, 9], [9, 9], [True, True]),
        (2, [-1, 0], [0, 2], [6, 9], [9, 8], [False, True]),
        (3, [-1, 0, 0], [0, 2, 3], [6, 9, 4], [9, 9, 9], [False, True, True]),
        (3, [-1, 0, 0], [0, 2, 2], [6, 9, 9], [9, 9, 9], [True, False, False]),
        (4, [-1, 0, 1, 1], [0, 1, 2, 3], [0, 0, 0, 0], [9, 9, 9, 9], [True, True, True, True]),
        (4, [-1, 0, 0, 0], [0, 1, 1, 1], [7, 1, 2, 3], [9, 9, 9, 9], [False, True, True, True]),
        (5, [-1, 0, 1, 1, 2], [0, 1, 2, 3, 4], [2, 4, 6, 8, 10 % 10], [9, 9, 9, 9, 9], [False, False, True, True, True]),
        (5, [-1, 0, 1, 1, 2], [0, 1, 2, 3, 4], [2, 4, 6, 8, 0], [9, 9, 9, 9, 9], [True, True, True, True, True]),
        (6, [-1, 0, 1, 2, 3, 3], [0, 1, 1, 1, 1, 1], [3, 3, 3, 3, 3, 3], [2, 9, 9, 9, 9, 9], [False, False, False, False, False, False]),
        (6, [-1, 0, 1, 2, 3, 3], [0, 1, 1, 1, 1, 1], [3, 3, 3, 3, 3, 3], [9, 2, 9, 9, 9, 9], [False, False, False, False, False, False]),
        (6, [-1, 0, 1, 2, 3, 3], [0, 1, 1, 1, 1, 1], [3, 3, 3, 3, 3, 3], [9, 9, 2, 9, 9, 9], [False, False, False, False, False, False]),
        (6, [-1, 0, 1, 2, 3, 3], [0, 1, 1, 1, 1, 1], [3, 3, 3, 3, 3, 3], [9, 9, 9, 2, 9, 9], [False, False, False, False, False, False]),
        (6, [-1, 0, 1, 2, 3, 3], [0, 1, 1, 1, 1, 1], [3, 3, 3, 3, 3, 3], [9, 9, 9, 9, 2, 9], [False, False, False, False, False, False]),
        (6, [-1, 0, 1, 2, 3, 3], [0, 1, 1, 1, 1, 1], [3, 3, 3, 3, 3, 3], [9, 9, 9, 9, 9, 2], [False, False, False, False, False, False]),
    ]
    for _ in range(30):
        n = rng.randint(1, 7)
        parent = [-1]
        edge_weight = [0]
        node_digit = [rng.randint(0, 9)]
        node_limit = [rng.randint(0, 9)]
        marked = [rng.random() < 0.35]
        for i in range(1, n):
            p = rng.randint(0, i - 1)
            parent.append(p)
            edge_weight.append(rng.randint(1, 5))
            node_digit.append(rng.randint(0, 9))
            node_limit.append(rng.randint(0, 9))
            marked.append(rng.random() < 0.35)
        cases.append((n, parent, edge_weight, node_digit, node_limit, marked))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 2000
        parent = [-1]
        edge_weight = [0]
        node_digit = [rng.randint(0, 9)]
        node_limit = [9]
        marked = [rng.random() < 0.25]
        for i in range(1, n):
            p = rng.randint(0, i - 1)
            parent.append(p)
            edge_weight.append(rng.randint(1, 10))
            node_digit.append(rng.randint(0, 9))
            node_limit.append(9)
            marked.append(rng.random() < 0.25)
        cases.append((n, parent, edge_weight, node_digit, node_limit, marked))
    return cases
