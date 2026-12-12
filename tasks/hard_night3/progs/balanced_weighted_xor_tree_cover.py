SPEC = '''
balanced_weighted_xor_tree_cover(parent, weights, labels)

Given a rooted tree with n nodes numbered 0..n-1, parent[i] is the parent of i and parent[0] == -1. weights[i] >= 0 is the cost of selecting node i. labels[i] >= 0 is the xor label of node i; a node is odd when labels[i] is odd.

Choose a set C of nodes to select. Selecting node c covers every node in the subtree rooted at c. The goal is to cover every odd-label node by at least one selected node, meaning for every odd node v there is some c in C such that c is an ancestor of v or c == v. Minimize the sum of weights[c] over c in C. Return the minimum total weight. For an empty tree return 0.

Rules:
- The tree is rooted at node 0 and is valid: every node i > 0 has parent[i] < i.
- Nodes with even labels need not be covered, but may be covered by selected ancestors.
- Selecting a node covers all descendants, odd or even.
- The answer is always finite because selecting all nodes is a valid cover.

Limits:
- 0 <= n <= 200000.
- weights[i] and labels[i] are nonnegative integers that fit in 64-bit signed integers.
- The solution must handle the largest sizes in about one second.

Example:
parent = [-1, 0, 1]
weights = [10, 1, 1]
labels = [0, 1, 1]
Odd nodes are 1 and 2. Selecting node 1 costs 1 and covers node 2, so the answer is 1.
'''

ENTRY = "balanced_weighted_xor_tree_cover"

def brute(parent, weights, labels):
    n = len(parent)
    if n == 0:
        return 0
    children = [[] for _ in range(n)]
    for i in range(n):
        p = parent[i]
        if p != -1:
            children[p].append(i)

    order = []
    stack = [0]
    while stack:
        u = stack.pop()
        order.append(u)
        stack.extend(children[u])

    subtree = [set() for _ in range(n)]
    for u in reversed(order):
        s = {u}
        for v in children[u]:
            s |= subtree[v]
        subtree[u] = s

    best = None
    for mask in range(1, 1 << n):
        selected = [i for i in range(n) if (mask >> i) & 1]
        ok = True
        for v in range(n):
            if labels[v] & 1:
                if not any(v in subtree[c] for c in selected):
                    ok = False
                    break
        if ok:
            cost = sum(weights[i] for i in selected)
            if best is None or cost < best:
                best = cost
    return best

def gen_small(rng):
    cases = [
        ([], [], []),
        ([-1], [0], [0]),
        ([-1], [5], [1]),
        ([-1], [5], [0]),
        ([-1, 0], [1, 1], [0, 1]),
        ([-1, 0], [1, 1], [1, 0]),
        ([-1, 0, 0], [3, 1, 2], [0, 1, 1]),
        ([-1, 0, 1], [10, 1, 1], [0, 1, 1]),
        ([-1, 0, 1, 2], [100, 1, 1, 1], [0, 0, 1, 1]),
        ([-1, 0, 1, 1], [100, 1, 1, 1], [0, 1, 1, 1]),
        ([-1, 0, 0, 1], [5, 1, 1, 1], [1, 0, 0, 1]),
        ([-1, 0, 0, 1, 2], [5, 1, 1, 1, 1], [0, 1, 1, 0, 1]),
        ([-1, 0, 1, 2, 3], [4, 2, 2, 2, 2], [1, 0, 1, 0, 1]),
        ([-1, 0, 0, 0, 0], [7, 3, 3, 3, 3], [0, 1, 1, 1, 1]),
        ([-1, 0, 1, 1, 1], [9, 4, 1, 1, 1], [0, 0, 1, 1, 1]),
    ]
    while len(cases) < 30:
        n = rng.randint(1, 7)
        parent = [-1] * n
        for i in range(1, n):
            parent[i] = rng.randint(0, i - 1)
        weights = [rng.choice([0, 1, 2, 5, 10]) for _ in range(n)]
        labels = [rng.choice([0, 1, 2, 3, 4]) for _ in range(n)]
        cases.append((parent, weights, labels))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        parent = [-1] * n
        for i in range(1, n):
            parent[i] = rng.randint(0, i - 1)
        weights = [rng.randint(1, 10 ** 9) for _ in range(n)]
        labels = [rng.choice([0, 1]) for _ in range(n)]
        cases.append((parent, weights, labels))
    return cases
