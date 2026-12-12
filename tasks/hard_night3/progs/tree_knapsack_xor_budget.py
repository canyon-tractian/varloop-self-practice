SPEC = '''
tree_knapsack_xor_budget(parents, weights, values, colors, budgets, capacity)

You are given a rooted tree on n nodes numbered 0..n-1. Node 0 is the root, and parents[i] is the parent of node i for i >= 1; parents[0] is -1 and parents[i] < i.

Each node i has:
- weights[i]: nonnegative integer weight,
- values[i]: nonnegative integer value,
- colors[i]: a 2-bit color, an integer in 0..3,
- budgets[i]: a 2-bit budget, an integer in 0..3.

Choose a subset S of nodes such that:
- sum_{i in S} weights[i] <= capacity, and
- for every node v, the XOR of colors[i] over selected nodes i in the subtree of v equals budgets[v].
  The XOR of an empty set is 0.

Maximize sum_{i in S} values[i]. Return the maximum value as an integer. Return -1 if no subset satisfies all constraints.

Input size limits: n <= 1000, colors and budgets are 0..3, capacity <= 40, weights are nonnegative integers, values are nonnegative integers. The solution must handle the largest sizes in about a second.

Worked example:
parents = [-1, 0, 1]
weights = [1, 1, 1]
values = [5, 10, 20]
colors = [1, 1, 0]
budgets = [0, 1, 0]
capacity = 2

The optimal selection is nodes 0 and 1. Its weight is 2, its value is 15, and the subtree XORs are: subtree(2) = 0, subtree(1) = 1, subtree(0) = 1 xor 1 = 0, matching budgets. Return 15.
'''

ENTRY = "tree_knapsack_xor_budget"

def brute(parents, weights, values, colors, budgets, capacity):
    n = len(parents)
    children = [[] for _ in range(n)]
    for i in range(1, n):
        children[parents[i]].append(i)

    best = -1
    for mask in range(1 << n):
        total_weight = 0
        total_value = 0
        xor_sub = [0] * n
        for i in range(n):
            if (mask >> i) & 1:
                total_weight += weights[i]
                total_value += values[i]
                xor_sub[i] = colors[i]
            else:
                xor_sub[i] = 0
        for i in reversed(range(n)):
            x = xor_sub[i]
            for j in children[i]:
                x ^= xor_sub[j]
            xor_sub[i] = x
        if total_weight <= capacity and all(xor_sub[i] == budgets[i] for i in range(n)):
            if best == -1 or total_value > best:
                best = total_value
    return best

def gen_small(rng):
    tuples = [
        ([], [], [], [], [], 0),
        ([-1], [0], [5], [0], [0], 0),
        ([-1], [1], [10], [1], [1], 1),
        ([-1], [2], [10], [1], [1], 1),
        ([-1], [0], [7], [2], [2], 0),
        ([-1], [1], [9], [0], [1], 5),
    ]
    for _ in range(30):
        n = rng.randint(1, 7)
        parents = [-1]
        for i in range(1, n):
            parents.append(rng.randint(0, i - 1))
        weights = [rng.randint(0, 2) for _ in range(n)]
        values = [rng.randint(0, 20) for _ in range(n)]
        colors = [rng.randint(0, 3) for _ in range(n)]
        budgets = [rng.randint(0, 3) for _ in range(n)]
        capacity = rng.randint(0, 4)
        tuples.append((parents, weights, values, colors, budgets, capacity))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 1000
        parents = [-1]
        for i in range(1, n):
            parents.append(rng.randint(0, i - 1))
        weights = [rng.randint(1, 3) for _ in range(n)]
        values = [rng.randint(1, 100) for _ in range(n)]
        colors = [rng.randint(0, 3) for _ in range(n)]
        budgets = [rng.randint(0, 3) for _ in range(n)]
        capacity = 40
        tuples.append((parents, weights, values, colors, budgets, capacity))
    return tuples
