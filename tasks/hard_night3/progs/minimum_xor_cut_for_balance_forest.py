import itertools

SPEC = '''
minimum_xor_cut_for_balance_forest(parent, values, edge_weight, target)

You are given a rooted tree with n nodes. parent[0] is -1; for i > 0, parent[i] is the parent of i and parent[i] < i. values[i] is the node value. edge_weight[0] is ignored; edge_weight[i] is the weight of the edge between i and parent[i].

You may cut any set of edges. After cutting, the tree becomes a forest whose components are rooted subtrees. The xor of values in every resulting component must equal target. Return the minimum total weight of cut edges, or -1 if no cut set makes every component xor equal to target.

Input limits: n up to 2000; values and target are 4-bit integers from 0 to 15; edge_weight entries are integers from 0 to 100. The solution must handle the largest inputs in about one second.

Worked example:
parent = [-1, 0, 1]
values = [1, 2, 3]
edge_weight = [0, 4, 5]
target = 1
Cutting edge 1-0 gives components {0} with xor 1 and {1, 2} with xor 2 xor 3 = 1. The minimum cost is 4.
'''

ENTRY = "minimum_xor_cut_for_balance_forest"


def brute(parent, values, edge_weight, target):
    n = len(parent)
    if n == 0:
        return 0
    children = [[] for _ in range(n)]
    for i in range(1, n):
        children[parent[i]].append(i)

    best = None
    for mask in range(1 << (n - 1)):
        cuts = {i + 1 for i in range(n - 1) if (mask >> i) & 1}
        roots = [i for i in range(n) if i == 0 or i in cuts]
        ok = True
        for root in roots:
            x = 0
            stack = [root]
            while stack:
                u = stack.pop()
                x ^= values[u]
                stack.extend(children[u])
            if x != target:
                ok = False
                break
        if ok:
            cost = sum(edge_weight[i] for i in cuts)
            if best is None or cost < best:
                best = cost
    return -1 if best is None else best


def gen_small(rng):
    cases = [
        ([], [], [], 0),
        ([-1], [7], [0], 7),
        ([-1], [7], [0], 8),
        ([-1, 0], [5, 5], [0, 9], 5),
        ([-1, 0], [5, 0], [0, 9], 5),
        ([-1, 0, 1], [1, 2, 3], [0, 4, 5], 1),
        ([-1, 0, 0], [1, 2, 3], [0, 1, 2], 0),  # invalid? kept only if tree valid below
    ]
    # Remove invalid case if present; rebuild cleanly.
    cases = [c for c in cases if len(c[0]) == len(c[1]) == len(c[2])]
    cases = [c for c in cases if all(c[0][i] < i for i in range(1, len(c[0])))]

    while len(cases) < 25:
        n = rng.randint(0, 6)
        parent = [-1]
        for i in range(1, n):
            parent.append(rng.randint(0, i - 1))
        values = [rng.randint(0, 3) for _ in range(n)]
        edge_weight = [0] + [rng.randint(0, 5) for _ in range(1, n)]
        target = rng.randint(0, 3)
        cases.append((parent, values, edge_weight, target))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 2000
        parent = [-1]
        for i in range(1, n):
            parent.append(rng.randint(0, i - 1))
        values = [rng.randint(0, 15) for _ in range(n)]
        edge_weight = [0] + [rng.randint(1, 20) for _ in range(1, n)]
        target = rng.randint(0, 15)
        cases.append((parent, values, edge_weight, target))
    return cases
