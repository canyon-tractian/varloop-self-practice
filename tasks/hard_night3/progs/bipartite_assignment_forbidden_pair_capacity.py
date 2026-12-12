SPEC = '''
bipartite_assignment_forbidden_pair_capacity(n, m, edges, forbidden, edge_budgets, left_capacities, right_capacities)

You are given a bipartite graph with left nodes 0..n-1 and right nodes 0..m-1.
- edges is a list of [l, r, cost] triples. cost is a nonnegative integer cost per unit of flow on edge (l, r).
- forbidden is a list of [l, r] pairs. Those pairs may not be used.
- edge_budgets is a list of integers with the same length as edges. edge_budgets[k] is the maximum number of units that may flow on edges[k].
- left_capacities is a list of n nonnegative integers. left_capacities[i] is the number of units left node i may send.
- right_capacities is a list of m nonnegative integers. right_capacities[j] is the number of units right node j may receive.

A feasible assignment assigns integer units from left nodes to right nodes along non-forbidden edges, respecting edge budgets, left capacities, and right capacities. It is a perfect matching when every unit of left capacity is assigned and every unit of right capacity is used; equivalently sum(left_capacities) == sum(right_capacities) and all capacities are exactly used. The cost of an assignment is the sum over used units of the edge cost.

Return exactly a tuple (feasible, total_cost, assignment):
- If no feasible assignment exists, return (False, None, []).
- Otherwise return (True, total_cost, assignment), where total_cost is an integer and assignment is a list of [l, r, units] for every edge with units > 0, sorted by l then r. Any optimal assignment is accepted.

Input limits: 0 <= n, m <= 60; len(edges) <= 3600; costs are integers from 0 to 10^9; capacities and budgets are integers from 0 to 3; len(forbidden) <= 1000. The solution must handle the largest inputs in about one second.

Worked example:
bipartite_assignment_forbidden_pair_capacity(
    2, 2,
    [[0, 0, 1], [0, 1, 2], [1, 0, 3], [1, 1, 4]],
    [[0, 0]],
    [1, 1, 1, 1],
    [1, 1],
    [1, 1]
)
returns (True, 5, [[0, 1, 1], [1, 0, 1]]), because edge (0, 0) is forbidden and the cheapest perfect assignment uses (0, 1) at cost 2 and (1, 0) at cost 3.
'''

ENTRY = "bipartite_assignment_forbidden_pair_capacity"


def brute(n, m, edges, forbidden, edge_budgets, left_capacities, right_capacities):
    forbidden_set = {(int(p[0]), int(p[1])) for p in forbidden}
    edge_list = []
    for idx, e in enumerate(edges):
        l = int(e[0])
        r = int(e[1])
        cost = int(e[2])
        if (l, r) in forbidden_set:
            continue
        budget = int(edge_budgets[idx]) if idx < len(edge_budgets) else 0
        if budget <= 0:
            continue
        edge_list.append((l, r, cost, budget))

    left_cap = [int(x) for x in left_capacities]
    right_cap = [int(x) for x in right_capacities]
    if sum(left_cap) != sum(right_cap):
        return (False, None, [])

    used_left = [0] * n
    used_right = [0] * m
    alloc = [0] * len(edge_list)
    best_cost = [None]
    best_assignment = [None]

    def dfs(idx, cost):
        if best_cost[0] is not None and cost > best_cost[0]:
            return
        if idx == len(edge_list):
            if used_left == left_cap and used_right == right_cap:
                if best_cost[0] is None or cost < best_cost[0]:
                    best_cost[0] = cost
                    best_assignment[0] = [
                        [edge_list[k][0], edge_list[k][1], alloc[k]]
                        for k in range(len(edge_list))
                        if alloc[k]
                    ]
            return

        l, r, edge_cost, budget = edge_list[idx]
        for units in range(0, budget + 1):
            if used_left[l] + units > left_cap[l]:
                continue
            if used_right[r] + units > right_cap[r]:
                continue
            used_left[l] += units
            used_right[r] += units
            alloc[idx] = units
            dfs(idx + 1, cost + edge_cost * units)
            used_left[l] -= units
            used_right[r] -= units
            alloc[idx] = 0

    dfs(0, 0)
    if best_cost[0] is None:
        return (False, None, [])
    return (True, best_cost[0], best_assignment[0])


def gen_small(rng):
    tuples = [
        (0, 0, [], [], [], [], []),
        (1, 1, [[0, 0, 5]], [], [1], [1], [1]),
        (1, 1, [[0, 0, 5]], [[0, 0]], [1], [1], [1]),
        (2, 2, [[0, 0, 1], [0, 1, 2], [1, 0, 3], [1, 1, 4]], [], [1, 1, 1, 1], [1, 1], [1, 1]),
        (2, 2, [[0, 0, 1], [0, 1, 1], [1, 0, 1], [1, 1, 1]], [], [1, 1, 1, 1], [1, 1], [1, 1]),
        (2, 2, [[0, 0, 1], [0, 1, 2], [1, 0, 3], [1, 1, 4]], [[0, 0]], [1, 1, 1, 1], [1, 1], [1, 1]),
        (1, 1, [[0, 0, 7]], [], [2], [2], [2]),
        (1, 1, [[0, 0, 7]], [], [1], [2], [2]),
        (1, 2, [[0, 0, 1], [0, 1, 1]], [], [1, 1], [1], [1, 1]),
        (1, 1, [[0, 0, 0]], [], [1], [1], [1]),
        (1, 1, [[0, 0, 10 ** 9]], [], [1], [1], [1]),
        (1, 1, [[0, 0, 9]], [], [3], [3], [3]),
        (2, 2, [[0, 0, 1], [0, 1, 2], [1, 0, 3], [1, 1, 4]], [[0, 0], [1, 1]], [1, 1, 1, 1], [1, 1], [1, 1]),
        (2, 2, [[0, 0, 1], [0, 1, 2], [1, 0, 3], [1, 1, 4]], [[0, 0], [0, 1]], [1, 1, 1, 1], [1, 1], [1, 1]),
        (3, 3, [[0, 0, 1], [1, 1, 2], [2, 2, 3]], [], [1, 1, 1], [1, 1, 1], [1, 1, 1]),
        (3, 3, [[0, 0, 1], [1, 1, 2], [2, 2, 3]], [[0, 0]], [1, 1, 1], [1, 1, 1], [1, 1, 1]),
        (2, 2, [[0, 0, 5], [0, 1, 1], [1, 0, 1], [1, 1, 5]], [], [1, 1, 1, 1], [1, 1], [1, 1]),
        (2, 2, [[0, 0, 2], [0, 1, 2], [1, 0, 2], [1, 1, 2]], [], [1, 1, 1, 1], [1, 1], [1, 1]),
        (2, 2, [[0, 0, 1], [0, 1, 1], [1, 0, 1], [1, 1, 1]], [[0, 0], [1, 1]], [1, 1, 1, 1], [1, 1], [1, 1]),
        (2, 2, [[0, 0, 1], [0, 1, 1], [1, 0, 1], [1, 1, 1]], [[0, 0], [0, 1], [1, 0]], [1, 1, 1, 1], [1, 1], [1, 1]),
        (1, 1, [[0, 0, 3]], [], [0], [1], [1]),
        (2, 1, [[0, 0, 1], [1, 0, 2]], [], [1, 1], [1, 1], [2]),
        (2, 2, [[0, 0, 1], [1, 1, 1]], [], [1, 1], [1, 1], [1, 1]),
        (2, 2, [[0, 0, 1], [1, 1, 1]], [[0, 0], [1, 1]], [1, 1], [1, 1], [1, 1]),
        (1, 1, [[0, 0, 4]], [], [1], [0], [0]),
    ]

    for _ in range(12):
        n = rng.randint(1, 2)
        m = rng.randint(1, 2)
        edges = []
        budgets = []
        for i in range(n):
            for j in range(m):
                if rng.random() < 0.75:
                    edges.append([i, j, rng.randint(0, 4)])
                    budgets.append(rng.randint(1, 2))
        forbidden = []
        for i in range(n):
            for j in range(m):
                if rng.random() < 0.15:
                    forbidden.append([i, j])
        left = [rng.randint(1, 2) for _ in range(n)]
        right = [rng.randint(1, 2) for _ in range(m)]
        tuples.append((n, m, edges, forbidden, budgets, left, right))

    return tuples


def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 60
        m = 60
        edges = []
        budgets = []
        for i in range(n):
            for j in range(m):
                if i == j:
                    cost = 1
                else:
                    cost = 100 + rng.randint(0, 50)
                edges.append([i, j, cost])
                budgets.append(1)

        forbidden = []
        seen = set()
        while len(forbidden) < 120:
            i = rng.randrange(n)
            j = rng.randrange(m)
            if i == j:
                continue
            key = (i, j)
            if key in seen:
                continue
            seen.add(key)
            forbidden.append([i, j])

        left = [1] * n
        right = [1] * m
        tuples.append((n, m, edges, forbidden, budgets, left, right))
    return tuples
