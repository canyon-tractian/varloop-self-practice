import random

SPEC = '''
root_path_xor_assignment: Given a rooted tree with two costly labels per node, assign labels so every root-to-leaf XOR is zero and minimize total cost.

Signature:
root_path_xor_assignment(n, parent, cost0, cost1)

Input:
- n is the number of nodes, 0 <= n <= 4096.
- parent is a list of length n. parent[0] == -1. For i >= 1, 0 <= parent[i] < i. Thus node 0 is the root and every node is reachable from node 0.
- cost0 and cost1 are lists of length n. cost0[i] is the cost of assigning label 0 to node i; cost1[i] is the cost of assigning label 1 to node i.
- Labels are bits: 0 or 1.
- Costs are integers with 0 <= cost <= 10^9.

Rule:
- Choose one label x_i in {0, 1} for every node i.
- For every leaf v, the XOR of labels along the path from node 0 to v must be 0.
- Minimize the sum of the chosen per-node costs.

Return value:
- Return the minimum possible total cost as an integer. For n == 0, return 0.

Limits:
- The solution must handle n = 4096 in about one second.

Worked example:
n = 3
parent = [-1, 0, 1]
cost0 = [10, 20, 30]
cost1 = [1, 2, 3]
The optimal assignment is x = [0, 1, 1], whose root-to-leaf XOR is 0 xor 1 xor 1 = 0 and whose cost is 10 + 2 + 3 = 15.
Return 15.
'''

ENTRY = "root_path_xor_assignment"


def brute(n, parent, cost0, cost1):
    children = [[] for _ in range(n)]
    for i in range(1, n):
        children[parent[i]].append(i)
    leaves = [i for i in range(n) if not children[i]]

    best = None
    for mask in range(1 << n):
        x = [(mask >> i) & 1 for i in range(n)]
        ok = True
        for leaf in leaves:
            p = 0
            v = leaf
            while v != -1:
                p ^= x[v]
                v = parent[v]
            if p != 0:
                ok = False
                break
        if not ok:
            continue
        cost = 0
        for i in range(n):
            cost += cost0[i] if x[i] == 0 else cost1[i]
        if best is None or cost < best:
            best = cost
    return best


def gen_small(rng):
    tuples = [
        (0, [], [], []),
        (1, [-1], [5], [7]),
        (2, [-1, 0], [10, 20], [1, 2]),
        (3, [-1, 0, 1], [10, 20, 30], [1, 2, 3]),
        (3, [-1, 0, 0], [4, 5, 6], [7, 8, 9]),
        (4, [-1, 0, 1, 2], [1, 2, 3, 4], [4, 3, 2, 1]),
        (4, [-1, 0, 0, 0], [1, 2, 3, 4], [4, 3, 2, 1]),
        (5, [-1, 0, 0, 1, 1], [1, 2, 3, 4, 5], [5, 4, 3, 2, 1]),
        (2, [-1, 0], [3, 4], [3, 4]),
        (3, [-1, 0, 1], [10 ** 9, 10 ** 9, 10 ** 9], [0, 0, 0]),
    ]
    while len(tuples) < 25:
        n = rng.randint(1, 8)
        parent = [-1]
        for i in range(1, n):
            parent.append(rng.randint(0, i - 1))
        cost0 = [rng.randint(0, 20) for _ in range(n)]
        cost1 = [rng.randint(0, 20) for _ in range(n)]
        tuples.append((n, parent, cost0, cost1))
    return tuples


def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 4096
        parent = [-1] * n
        for i in range(1, n):
            parent[i] = (i - 1) // 2
        cost0 = [rng.randint(0, 10 ** 9) for _ in range(n)]
        cost1 = [rng.randint(0, 10 ** 9) for _ in range(n)]
        tuples.append((n, parent, cost0, cost1))
    return tuples
