import random
import itertools

SPEC = '''min_cost_flow_convex_edge_prices(n, edges, supplies, demands)

Given a directed graph with convex edge costs and integer capacities, compute the minimum total cost of an integer flow that satisfies the given supplies and demands.

Arguments:
- n: number of nodes, indexed 0..n-1.
- edges: list of (u, v, capacity, unit_costs). Edge u -> v has integer capacity 0..30. unit_costs has length capacity and is nondecreasing; unit_costs[i] is the cost of sending the (i+1)-th unit of flow on that edge. The cost of sending x units on the edge is sum(unit_costs[:x]).
- supplies: list length n of nonnegative integers; node i must send supplies[i] units.
- demands: list length n of nonnegative integers; node i must receive demands[i] units.

Flow conservation: for every node i, sum of flow out of i minus sum of flow into i equals supplies[i] - demands[i]. Flow on each edge is an integer between 0 and capacity.

Return value:
- An integer: the minimum total cost, or -1 if the instance is infeasible or supplies and demands do not balance.

Input size limits:
- 0 <= n <= 120
- 0 <= len(edges) <= 300
- capacity 0..30
- len(unit_costs) == capacity
- unit_costs are nondecreasing nonnegative integers <= 1000
- supplies and demands are nonnegative integers length n
- sum(supplies) == sum(demands) <= 60
- A correct solution must handle the largest instances in about one second.

Worked example:
min_cost_flow_convex_edge_prices(2, [(0, 1, 2, [1, 2])], [2, 0], [0, 2]) returns 3, because sending 2 units on edge 0 -> 1 costs 1 + 2 = 3.
'''

ENTRY = "min_cost_flow_convex_edge_prices"


def brute(n, edges, supplies, demands):
    if len(supplies) != n or len(demands) != n:
        return -1
    if any(x < 0 for x in supplies) or any(x < 0 for x in demands):
        return -1
    if sum(supplies) != sum(demands):
        return -1
    ranges = [range(edge[2] + 1) for edge in edges]
    best = None
    for flows in itertools.product(*ranges):
        net = [0] * n
        for (u, v, capacity, unit_costs), x in zip(edges, flows):
            net[u] += x
            net[v] -= x
        feasible = True
        for i in range(n):
            if net[i] != supplies[i] - demands[i]:
                feasible = False
                break
        if not feasible:
            continue
        cost = 0
        for (u, v, capacity, unit_costs), x in zip(edges, flows):
            cost += sum(unit_costs[:x])
        if best is None or cost < best:
            best = cost
    return -1 if best is None else best


def _random_small(rng):
    n = rng.choice([1, 2, 3, 4])
    edges = []
    for _ in range(rng.randint(0, 4)):
        if n < 2:
            break
        u = rng.randrange(n)
        v = rng.randrange(n)
        if u == v:
            continue
        capacity = rng.choice([0, 1, 2])
        unit_costs = []
        current = rng.randint(0, 3)
        for _ in range(capacity):
            current += rng.choice([0, 0, 1])
            unit_costs.append(current)
        edges.append((u, v, capacity, unit_costs))
    supplies = [0] * n
    demands = [0] * n
    total = rng.choice([0, 1, 2])
    if total and n > 1:
        s = rng.randrange(n)
        t = rng.randrange(n)
        while t == s:
            t = rng.randrange(n)
        supplies[s] = total
        demands[t] = total
    return (n, edges, supplies, demands)


def gen_small(rng):
    cases = [
        (0, [], [], []),
        (1, [], [0], [0]),
        (2, [(0, 1, 1, [5])], [1, 0], [0, 1]),
        (3, [(0, 2, 1, [3]), (0, 2, 1, [3])], [1, 0, 0], [0, 0, 1]),
        (2, [(0, 1, 0, [])], [0, 0], [0, 0]),
        (2, [(0, 1, 2, [0, 0])], [2, 0], [0, 2]),
        (2, [(0, 1, 1, [1000])], [1, 0], [0, 1]),
        (2, [], [1, 0], [0, 0]),
        (3, [], [1, 0, 0], [0, 0, 1]),
        (1, [], [1], [0]),
        (2, [(0, 1, 1, [1]), (0, 1, 1, [2])], [1, 0], [0, 1]),
        (3, [(0, 1, 1, [4]), (1, 2, 1, [6])], [1, 0, 0], [0, 0, 1]),
    ]
    for _ in range(20):
        cases.append(_random_small(rng))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 120
        edges = []
        for _ in range(300):
            u = rng.randrange(n)
            v = rng.randrange(n)
            if u == v:
                v = (u + 1) % n
            capacity = rng.randint(1, 30)
            unit_costs = []
            current = rng.randint(0, 20)
            for _ in range(capacity):
                current += rng.choice([0, 1, 2])
                unit_costs.append(current)
            edges.append((u, v, capacity, unit_costs))
        total = 60
        supplies = [0] * n
        demands = [0] * n
        sources = list(range(0, 20))
        sinks = list(range(100, 120))
        remaining = total
        for i in sources:
            if remaining <= 0:
                break
            value = min(remaining, rng.randint(1, 10))
            supplies[i] = value
            remaining -= value
        if remaining > 0:
            supplies[sources[0]] += remaining
        remaining = total
        for j in sinks:
            if remaining <= 0:
                break
            value = min(remaining, rng.randint(1, 10))
            demands[j] = value
            remaining -= value
        if remaining > 0:
            demands[sinks[0]] += remaining
        cases.append((n, edges, supplies, demands))
    return cases
