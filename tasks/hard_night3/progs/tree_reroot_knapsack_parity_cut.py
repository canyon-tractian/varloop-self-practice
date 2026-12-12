SPEC = '''
tree_reroot_knapsack_parity_cut(n, parent, weights, capacity, costs)

Rooted tree at node 0. parent[0] is -1 and 0 <= parent[i] < i for i >= 1.
Each node i has nonnegative integer weight weights[i] and cost costs[i].

For each node v, consider the subtree T_v: all nodes reachable from v by following parent-child edges downward, including v. Choose a subset S of T_v.
- Knapsack constraint: sum_{i in S} weights[i] <= capacity.
- Parity-even constraint: sum_{i in S} weights[i] is even.
- Minimax cost of S is max_{i in S} costs[i]; the empty subset has cost 0.

For each v, find the maximum achievable even weight under the knapsack constraint. Among subsets achieving that maximum weight, choose the one with the smallest minimax cost.

Return a list of length n, one tuple (max_even_weight, minimax_cost) per node v, in node order.

Limits: 1 <= n <= 2000; weights and costs are integers between 0 and 20; capacity is an integer between 0 and 500. The solution must handle the largest cases in about a second.

Worked example:
tree_reroot_knapsack_parity_cut(3, [-1, 0, 0], [2, 4, 6], 8, [5, 1, 9])
returns [(8, 9), (4, 1), (6, 9)]
'''

ENTRY = "tree_reroot_knapsack_parity_cut"

def brute(n, parent, weights, capacity, costs):
    children = [[] for _ in range(n)]
    for i in range(1, n):
        children[parent[i]].append(i)

    subtree_nodes = []
    for v in range(n):
        nodes = []
        stack = [v]
        while stack:
            u = stack.pop()
            nodes.append(u)
            stack.extend(children[u])
        subtree_nodes.append(nodes)

    answers = []
    for v in range(n):
        nodes = subtree_nodes[v]
        best_weight = 0
        best_cost = 0
        for mask in range(1, 1 << len(nodes)):
            weight = 0
            cost = 0
            for j, i in enumerate(nodes):
                if (mask >> j) & 1:
                    weight += weights[i]
                    if costs[i] > cost:
                        cost = costs[i]
            if weight <= capacity and (weight % 2 == 0):
                if weight > best_weight or (weight == best_weight and cost < best_cost):
                    best_weight = weight
                    best_cost = cost
        answers.append((best_weight, best_cost))
    return answers

def gen_small(rng):
    cases = [
        (1, [-1], [5], 10, [7]),
        (1, [-1], [4], 10, [7]),
        (1, [-1], [2], 1, [9]),
        (1, [-1], [0], 0, [3]),
        (2, [-1, 0], [3, 5], 8, [1, 2]),
        (2, [-1, 0], [2, 4], 5, [3, 4]),
        (2, [-1, 0], [6, 6], 12, [2, 2]),
        (3, [-1, 0, 0], [2, 4, 6], 8, [5, 1, 9]),
        (3, [-1, 0, 1], [1, 2, 3], 6, [4, 5, 6]),
        (4, [-1, 0, 0, 1], [2, 2, 4, 2], 6, [1, 9, 2, 8]),
        (5, [-1, 0, 1, 2, 3], [1, 2, 3, 4, 5], 10, [9, 8, 7, 6, 5]),
        (6, [-1, 0, 0, 1, 2, 3], [0, 0, 0, 0, 0, 0], 0, [0, 0, 0, 0, 0, 0]),
    ]
    while len(cases) < 30:
        n = rng.randint(1, 6)
        parent = [-1] + [rng.randint(0, i - 1) for i in range(1, n)]
        weights = [rng.randint(0, 6) for _ in range(n)]
        costs = [rng.randint(0, 5) for _ in range(n)]
        capacity = rng.randint(0, 10)
        cases.append((n, parent, weights, capacity, costs))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 2000
        parent = [-1] + [rng.randint(0, i - 1) for i in range(1, n)]
        weights = [rng.randint(1, 20) for _ in range(n)]
        costs = [rng.randint(1, 10) for _ in range(n)]
        capacity = 500
        cases.append((n, parent, weights, capacity, costs))
    return cases
