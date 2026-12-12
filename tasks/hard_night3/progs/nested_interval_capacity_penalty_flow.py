SPEC = '''
nested_interval_capacity_penalty_flow(nodes)

nodes is a list of tuples (parent, demand, capacity, activate_cost, skip_penalty).
parent is -1 for the root interval, otherwise the index of the parent interval.
Intervals are nested: a child interval is contained in its parent interval.

Choose a set A of nodes to activate. The active set must be closed under ancestors: if a node is active, every ancestor of that node must also be active.
For an active node i, flow through i equals demand[i]; for an inactive node, flow through i is 0.
Capacity constraint: flow through i <= capacity[i].
Cost: sum of activate_cost[i] for i in A plus sum of skip_penalty[i] for i not in A.
Return the minimum possible cost as an int.

Input size limits: len(nodes) up to 3000; demand, capacity, activate_cost, skip_penalty are nonnegative integers up to 10**9.
The solution must handle the largest inputs in about a second.

Worked example:
nodes = [(-1, 1, 10, 10, 20), (0, 1, 10, 1, 100), (1, 1, 10, 1, 100)]
The optimal active set is {0, 1, 2}; cost = 10 + 1 + 1 = 12.
Return 12.
'''

ENTRY = "nested_interval_capacity_penalty_flow"

def brute(nodes):
    n = len(nodes)
    best = None
    for mask in range(1 << n):
        active = [((mask >> i) & 1) == 1 for i in range(n)]
        ok = True
        for i in range(n):
            if not active[i]:
                continue
            p = nodes[i][0]
            while p != -1:
                if not active[p]:
                    ok = False
                    break
                p = nodes[p][0]
            if not ok:
                break
        if not ok:
            continue
        cost = 0
        for i in range(n):
            parent, demand, capacity, activate_cost, skip_penalty = nodes[i]
            if active[i]:
                if demand > capacity:
                    ok = False
                    break
                cost += activate_cost
            else:
                cost += skip_penalty
        if not ok:
            continue
        if best is None or cost < best:
            best = cost
    return best

def gen_small(rng):
    cases = [
        ([],),
        ([(-1, 0, 0, 0, 0)],),
        ([(-1, 5, 10, 1, 100)],),
        ([(-1, 5, 10, 100, 1)],),
        ([(-1, 5, 1, 0, 100)],),
        ([(-1, 1, 10, 10, 20), (0, 1, 10, 1, 100), (1, 1, 10, 1, 100)],),
        ([(-1, 5, 1, 0, 100), (0, 1, 10, 0, 100)],),
        ([(-1, 2, 5, 3, 4), (0, 1, 5, 3, 4), (0, 2, 5, 3, 4)],),
        ([(-1, 0, 0, 7, 9), (0, 0, 0, 7, 9), (0, 0, 0, 7, 9)],),
        ([(-1, 3, 3, 0, 100), (0, 3, 3, 0, 100), (1, 3, 3, 0, 100)],),
        ([(-1, 4, 4, 2, 2), (0, 4, 4, 2, 2)],),
        ([(-1, 1, 1, 5, 5), (0, 1, 1, 5, 5), (0, 1, 1, 5, 5)],),
    ]
    while len(cases) < 25:
        n = rng.randint(0, 8)
        nodes = []
        for i in range(n):
            parent = -1 if i == 0 else rng.randint(0, i - 1)
            demand = rng.randint(0, 3)
            capacity = demand + rng.randint(0, 3)
            activate_cost = rng.randint(0, 5)
            skip_penalty = rng.randint(0, 5)
            nodes.append((parent, demand, capacity, activate_cost, skip_penalty))
        cases.append((nodes,))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 3000
        nodes = []
        for i in range(n):
            parent = -1 if i == 0 else rng.randint(0, i - 1)
            demand = rng.randint(0, 2)
            capacity = demand + rng.randint(0, 5)
            activate_cost = rng.randint(0, 10)
            skip_penalty = rng.randint(0, 10)
            nodes.append((parent, demand, capacity, activate_cost, skip_penalty))
        cases.append((nodes,))
    return cases
