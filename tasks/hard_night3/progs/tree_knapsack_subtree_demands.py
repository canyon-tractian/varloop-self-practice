import random

SPEC = '''
tree_knapsack_subtree_demands(n, parent, weights, profits, edge_cap, child_cap, budget)

Return the maximum total profit obtainable by selecting a subset of nodes of a rooted tree, subject to subtree-compatibility and parent-child budget constraints.

Input guarantees:
- Nodes are 0..n-1. Node 0 is the root. parent[0] = -1 and parent[i] < i for i > 0.
- Each node has at most two children.
- weights, profits, edge_cap, child_cap, and budget are nonnegative integers.
- n <= 2000, weights[i] <= 3, profits[i] <= 10, edge_cap[i] <= 4, child_cap[i] <= 6, and budget <= 80.
- edge_cap[0] is ignored.

Rules for a selected set S:
- The empty set is allowed and has profit 0.
- If S is nonempty, then 0 is in S.
- If i is in S and i != 0, then parent[i] is in S.
- If i is in S and i != 0, then weights[i] <= edge_cap[i].
- If i is in S, then the sum of weights[j] over selected children j of i is at most child_cap[i].
- The sum of weights[i] over i in S is at most budget.

Return the maximum sum of profits[i] over i in S as an integer.

Worked example:
n = 3
parent = [-1, 0, 0]
weights = [2, 3, 4]
profits = [5, 6, 7]
edge_cap = [0, 3, 4]
child_cap = [7, 0, 0]
budget = 6

Selecting root and child 2 gives weight 2 + 4 = 6, profit 5 + 7 = 12, and the selected child weight sum is 4 <= 7. Selecting root and child 1 gives profit 11. Selecting all three exceeds the budget. The return value is 12.
'''

ENTRY = "tree_knapsack_subtree_demands"


def brute(n, parent, weights, profits, edge_cap, child_cap, budget):
    best = 0
    children = [[] for _ in range(n)]
    for i in range(1, n):
        children[parent[i]].append(i)

    for mask in range(1, 1 << n):
        selected = [i for i in range(n) if (mask >> i) & 1]
        selected_set = set(selected)

        if 0 not in selected_set:
            continue

        total_weight = 0
        ok = True
        for i in selected:
            total_weight += weights[i]
            if i != 0 and weights[i] > edge_cap[i]:
                ok = False
                break
        if not ok or total_weight > budget:
            continue

        for i in selected:
            if i != 0 and parent[i] not in selected_set:
                ok = False
                break
        if not ok:
            continue

        for i in selected:
            child_weight = sum(weights[j] for j in children[i] if j in selected_set)
            if child_weight > child_cap[i]:
                ok = False
                break
        if not ok:
            continue

        best = max(best, sum(profits[i] for i in selected))

    return best


def gen_small(rng):
    cases = [
        (0, [], [], [], [], [], 0),
        (1, [-1], [5], [10], [0], [0], 10),
        (1, [-1], [11], [10], [0], [0], 10),
        (2, [-1, 0], [1, 1], [1, 5], [0, 1], [1, 0], 2),
        (2, [-1, 0], [1, 2], [1, 5], [0, 1], [2, 0], 3),
        (2, [-1, 0], [1, 1], [1, 5], [0, 1], [0, 0], 2),
        (3, [-1, 0, 0], [0, 5, 5], [0, 5, 5], [0, 5, 5], [5, 0, 0], 10),
        (3, [-1, 0, 0], [2, 3, 4], [5, 6, 7], [0, 3, 4], [7, 0, 0], 6),
        (2, [-1, 0], [0, 0], [0, 0], [0, 0], [0, 0], 0),
        (2, [-1, 0], [3, 3], [4, 4], [0, 3], [3, 0], 3),
    ]

    while len(cases) < 28:
        n = rng.randint(1, 8)
        parent = [-1]
        for i in range(1, n):
            parent.append(rng.randrange(i))
        weights = [rng.randint(0, 3) for _ in range(n)]
        profits = [rng.randint(0, 5) for _ in range(n)]
        edge_cap = [0] + [rng.randint(0, 4) for _ in range(n - 1)]
        child_cap = [rng.randint(0, 5) for _ in range(n)]
        budget = rng.randint(0, 8)
        cases.append((n, parent, weights, profits, edge_cap, child_cap, budget))

    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 2000
        parent = [-1] + [(i - 1) // 2 for i in range(1, n)]
        weights = [rng.randint(1, 3) for _ in range(n)]
        profits = [rng.randint(1, 10) for _ in range(n)]
        edge_cap = [0] + [rng.randint(1, 4) for _ in range(n - 1)]
        child_cap = [rng.randint(0, 6) for _ in range(n)]
        budget = 80
        cases.append((n, parent, weights, profits, edge_cap, child_cap, budget))
    return cases
