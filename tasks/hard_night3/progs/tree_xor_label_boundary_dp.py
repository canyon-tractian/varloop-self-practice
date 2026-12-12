SPEC = '''tree_xor_label_boundary_dp(n, parent, a, leaf_targets, w)

You are given a rooted tree with n nodes, indexed 0..n-1, rooted at node 0. parent[i] is the parent of i for i >= 1, and parent[0] is -1. Node i has a bit a[i]. Every node is assigned a bit x[i]. The cost of assigning x[i] is w[i] if x[i] != a[i], otherwise 0. For every leaf i (a node with no children), the parity of x[j] over the root-to-i path must equal leaf_targets[i]. leaf_targets[i] is None for non-leaves. Return the minimum possible sum of node costs.

Input limits: n can be as large as 100000. parent is a valid rooted-tree parent list. a[i] and leaf_targets[i], when not None, are 0/1. w[i] are nonnegative integers up to 10^9. At least one leaf exists. The solution must handle the largest inputs in about one second.

Worked example: tree_xor_label_boundary_dp(3, [-1, 0, 0], [0, 1, 0], [None, 0, 1], [5, 2, 3]) returns 5.'''

ENTRY = "tree_xor_label_boundary_dp"

def brute(n, parent, a, leaf_targets, w):
    # Direct enumeration over all 2^n label assignments.
    if n == 0:
        return 0
    children = [[] for _ in range(n)]
    for i in range(1, n):
        children[parent[i]].append(i)
    leaves = [i for i in range(n) if not children[i]]
    best = None
    for mask in range(1 << n):
        x = [(mask >> i) & 1 for i in range(n)]
        parity = [0] * n
        parity[0] = x[0]
        stack = [0]
        while stack:
            u = stack.pop()
            for v in children[u]:
                parity[v] = parity[u] ^ x[v]
                stack.append(v)
        ok = True
        for i in leaves:
            if parity[i] != leaf_targets[i]:
                ok = False
                break
        if not ok:
            continue
        cost = 0
        for i in range(n):
            if x[i] != a[i]:
                cost += w[i]
        if best is None or cost < best:
            best = cost
    return best

def gen_small(rng):
    cases = [
        (0, [], [], [], []),
        (1, [-1], [0], [0], [0]),
        (1, [-1], [1], [1], [9]),
        (1, [-1], [0], [1], [7]),
        (1, [-1], [0], [1], [10 ** 9]),
        (2, [-1, 0], [0, 0], [None, 1], [3, 4]),
        (2, [-1, 0], [0, 0], [None, 0], [0, 0]),
        (3, [-1, 0, 0], [0, 1, 0], [None, 0, 1], [5, 2, 3]),
        (3, [-1, 0, 0], [0, 0, 0], [None, 1, 1], [10, 1, 1]),
        (4, [-1, 0, 1, 2], [0, 0, 0, 0], [None, None, None, 1], [1, 1, 1, 1]),
        (4, [-1, 0, 0, 0], [0, 0, 0, 0], [None, 0, 1, 1], [1, 1, 1, 1]),
        (5, [-1, 0, 0, 1, 2], [0, 0, 0, 0, 0], [None, None, None, 0, 1], [1, 1, 1, 1, 1]),
    ]
    while len(cases) < 28:
        n = rng.randint(1, 5)
        parent = [-1]
        for i in range(1, n):
            parent.append(rng.randint(0, i - 1))
        children = [[] for _ in range(n)]
        for i in range(1, n):
            children[parent[i]].append(i)
        leaf_targets = [None] * n
        for i in range(n):
            if not children[i]:
                leaf_targets[i] = rng.randint(0, 1)
        a = [rng.randint(0, 1) for _ in range(n)]
        w = [rng.randint(0, 5) for _ in range(n)]
        cases.append((n, parent, a, leaf_targets, w))
    return cases

def gen_large(rng):
    n = 100000

    parent = [-1] + list(range(n - 1))
    leaf_targets = [None] * n
    leaf_targets[n - 1] = rng.randint(0, 1)
    a = [rng.randint(0, 1) for _ in range(n)]
    w = [rng.randint(0, 10 ** 9) for _ in range(n)]
    path_case = (n, parent, a, leaf_targets, w)

    parent = [-1] + [0] * (n - 1)
    leaf_targets = [None] + [rng.randint(0, 1) for _ in range(n - 1)]
    a = [rng.randint(0, 1) for _ in range(n)]
    w = [rng.randint(0, 10 ** 9) for _ in range(n)]
    star_case = (n, parent, a, leaf_targets, w)

    parent = [-1] + [(i - 1) // 2 for i in range(1, n)]
    leaf_targets = [None] * n
    for i in range(n):
        if 2 * i + 1 >= n:
            leaf_targets[i] = rng.randint(0, 1)
    a = [rng.randint(0, 1) for _ in range(n)]
    w = [rng.randint(0, 10 ** 9) for _ in range(n)]
    tree_case = (n, parent, a, leaf_targets, w)

    return [path_case, star_case, tree_case]
