SPEC = '''
min_cut_with_side_costs_and_budget(n, left_cost, right_cost, edges, heavy_threshold, budget)

You are given n vertices numbered 0 through n-1. Each vertex i has a nonnegative integer left_cost[i] and right_cost[i]. Each edge is a tuple (u, v, weight) with u < v and weight >= 0. An edge is heavy when weight >= heavy_threshold.

Choose a partition of the vertices into a left side and a right side. Assignment value 0 means left and 1 means right. The objective is:

    sum_{i assigned 0} left_cost[i] + sum_{i assigned 1} right_cost[i]
    + sum_{edges crossing the partition} weight(edge)

The partition is feasible only when the number of crossing heavy edges is at most budget.

Return a tuple (objective, assignment), where assignment is a list of n integers, each 0 or 1. If several feasible partitions have the same objective, return the lexicographically smallest assignment list.

Input limits: 0 <= n <= 250, 0 <= len(edges) <= 1500, 0 <= left_cost[i], right_cost[i], weight <= 1000, 0 <= heavy_threshold <= 1000, 0 <= budget <= 10**9. The solution must handle the largest sizes in about one second.

Worked example:
    min_cut_with_side_costs_and_budget(2, [1, 2], [3, 4], [(0, 1, 10)], 5, 0)
    returns (3, [0, 0])
    because the heavy edge cannot cross when budget is 0, and assigning both vertices to the left costs 1 + 2 = 3.
'''

ENTRY = "min_cut_with_side_costs_and_budget"

def brute(n, left_cost, right_cost, edges, heavy_threshold, budget):
    best = None
    best_assignment = None
    for assignment in itertools.product([0, 1], repeat=n):
        assignment = list(assignment)
        side = 0
        for i in range(n):
            side += left_cost[i] if assignment[i] == 0 else right_cost[i]
        cut = 0
        crossing_heavy = 0
        for u, v, weight in edges:
            if assignment[u] != assignment[v]:
                cut += weight
                if weight >= heavy_threshold:
                    crossing_heavy += 1
        if crossing_heavy > budget:
            continue
        total = side + cut
        if best is None or total < best or (total == best and assignment < best_assignment):
            best = total
            best_assignment = assignment
    return (best, best_assignment)

def gen_small(rng):
    cases = [
        (0, [], [], [], 10, 0),
        (1, [5], [9], [], 10, 0),
        (1, [5], [5], [], 10, 0),
        (2, [1, 2], [3, 4], [], 10, 0),
        (2, [0, 0], [0, 0], [(0, 1, 10)], 10, 0),
        (2, [0, 0], [0, 0], [(0, 1, 10)], 10, 1),
        (2, [2, 2], [0, 0], [(0, 1, 3)], 5, 0),
        (3, [1, 2, 3], [4, 5, 6], [(0, 1, 1), (1, 2, 2), (0, 2, 3)], 2, 1),
        (3, [0, 0, 0], [100, 100, 100], [(0, 1, 50), (1, 2, 50), (0, 2, 50)], 10, 0),
        (3, [0, 0, 0], [100, 100, 100], [(0, 1, 50), (1, 2, 50), (0, 2, 50)], 10, 3),
        (4, [5, 5, 5, 5], [5, 5, 5, 5], [(0, 1, 1), (1, 2, 1), (2, 3, 1)], 2, 0),
        (4, [5, 5, 5, 5], [5, 5, 5, 5], [(0, 1, 1), (1, 2, 1), (2, 3, 1)], 2, 3),
        (4, [0, 0, 0, 0], [0, 0, 0, 0], [(0, 1, 7), (1, 2, 7), (2, 3, 7), (0, 3, 7)], 7, 1),
        (4, [10**9, 0, 0, 0], [0, 10**9, 0, 0], [(0, 1, 1)], 5, 0),
        (5, [0, 0, 0, 0, 0], [0, 0, 0, 0, 0], [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 4, 1)], 2, 0),
        (5, [0, 0, 0, 0, 0], [0, 0, 0, 0, 0], [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 4, 1)], 2, 4),
        (5, [1, 2, 3, 4, 5], [5, 4, 3, 2, 1], [(0, 2, 9), (1, 3, 9)], 8, 1),
        (6, [0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0], [(0, 1, 20), (2, 3, 20), (4, 5, 20)], 20, 0),
        (6, [0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0], [(0, 1, 20), (2, 3, 20), (4, 5, 20)], 20, 3),
        (6, [3, 1, 4, 1, 5, 9], [9, 5, 1, 4, 1, 3], [(0, 1, 2), (1, 2, 2), (2, 3, 2), (3, 4, 2), (4, 5, 2)], 3, 2),
        (7, [0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0], [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 4, 1), (4, 5, 1), (5, 6, 1)], 2, 0),
        (7, [0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0], [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 4, 1), (4, 5, 1), (5, 6, 1)], 2, 6),
        (2, [10**9, 10**9], [0, 0], [(0, 1, 10**9)], 10**9, 0),
        (3, [0, 0, 0], [0, 0, 0], [(0, 1, 1), (1, 2, 1)], 1, 0),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 5)
        left = [rng.randint(0, 20) for _ in range(n)]
        right = [rng.randint(0, 20) for _ in range(n)]
        edges = []
        for u in range(n):
            for v in range(u + 1, n):
                if rng.random() < 0.35:
                    edges.append((u, v, rng.randint(0, 15)))
        threshold = rng.randint(0, 15)
        budget = rng.randint(0, len(edges))
        cases.append((n, left, right, edges, threshold, budget))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 250
        left = [rng.randint(0, 1000) for _ in range(n)]
        right = [rng.randint(0, 1000) for _ in range(n)]
        edges = []
        seen = set()
        while len(edges) < 1500:
            u = rng.randrange(n)
            v = rng.randrange(n)
            if u == v:
                continue
            if u > v:
                u, v = v, u
            if (u, v) in seen:
                continue
            seen.add((u, v))
            edges.append((u, v, rng.randint(0, 1000)))
        threshold = rng.randint(100, 900)
        budget = 10**9
        cases.append((n, left, right, edges, threshold, budget))
    return cases
