import itertools

SPEC = '''
minimum_cost_flow_lex_min_nested(n, s, t, edges, groups, group_capacities, penalties, required_flow)

Return the lexicographically smallest objective tuple (total_cost, total_penalty, used_edges), or None if no feasible flow exists.

Input:
- n: number of nodes, indexed 0..n-1. s is the source and t is the sink, s != t.
- edges: list of (u, v, cap, cost), where 0 <= u, v < n, cap >= 0, cost >= 0.
- groups: list of lists of edge indices. Each group is a set of edge indices and the groups are nested. group_capacities[j] is B_j.
- penalties: list of ints p_e >= 0, one per edge. If edge e carries positive flow, pay p_e once.
- required_flow: integer F >= 0.

Feasible flow:
- integer flow x_e in [0, cap_e] for every edge e;
- flow conservation at every node except s and t;
- net flow out of s equals F and net flow into t equals F;
- for every group j, sum_{e in group j} x_e <= B_j.

Objective, compared lexicographically:
1. total_cost = sum_e cost_e * x_e;
2. total_penalty = sum_{e: x_e > 0} p_e;
3. used_edges = number of edges with x_e > 0.

Return (total_cost, total_penalty, used_edges), or None.

Input limits: n up to 250, edges up to 1200, groups up to 40, capacities up to 10^9, costs and penalties up to 10^6, required_flow up to 10^9. A correct solution must handle the largest sizes in about one second.

Worked example:
minimum_cost_flow_lex_min_nested(2, 0, 1, [(0, 1, 5, 3)], [], [], [2], 2)
returns (6, 2, 1), because x_0 = 2, cost = 3*2 = 6, the edge is used so penalty = 2, and used_edges = 1.
'''

ENTRY = "minimum_cost_flow_lex_min_nested"

def brute(n, s, t, edges, groups, group_capacities, penalties, required_flow):
    m = len(edges)
    ranges = [range(0, e[2] + 1) for e in edges]
    best = None
    for xs in itertools.product(*ranges):
        net = [0] * n
        for (u, v, cap, cost), x in zip(edges, xs):
            net[u] += x
            net[v] -= x
        ok = True
        for v in range(n):
            if v == s:
                if net[v] != required_flow:
                    ok = False
                    break
            elif v == t:
                if net[v] != -required_flow:
                    ok = False
                    break
            else:
                if net[v] != 0:
                    ok = False
                    break
        if not ok:
            continue
        ok = True
        for group, B in zip(groups, group_capacities):
            if sum(xs[i] for i in group) > B:
                ok = False
                break
        if not ok:
            continue
        cost = sum(e[3] * x for e, x in zip(edges, xs))
        penalty = sum(p for p, x in zip(penalties, xs) if x > 0)
        used = sum(1 for x in xs if x > 0)
        obj = (cost, penalty, used)
        if best is None or obj < best:
            best = obj
    return best

def gen_small(rng):
    tuples = [
        (2, 0, 1, [], [], [], [], 0),
        (2, 0, 1, [], [], [], [], 1),
        (2, 0, 1, [(0, 1, 2, 5)], [], [], [3], 1),
        (2, 0, 1, [(0, 1, 2, 5)], [], [], [3], 0),
        (2, 0, 1, [(0, 1, 0, 5)], [], [], [3], 0),
        (2, 0, 1, [(0, 1, 1, 2), (0, 1, 1, 2)], [], [], [1, 1], 1),
        (2, 0, 1, [(0, 1, 1, 5), (0, 1, 1, 1)], [], [], [10, 100], 1),
        (2, 0, 1, [(0, 1, 1, 2), (0, 1, 1, 2)], [], [], [5, 1], 1),
        (2, 0, 1, [(0, 1, 2, 1), (0, 1, 1, 1), (0, 1, 1, 1)], [], [], [20, 10, 10], 2),
        (2, 0, 1, [(0, 1, 1, 1), (0, 1, 1, 1)], [[0, 1]], [1], [0, 0], 2),
        (2, 0, 1, [(0, 1, 1, 1), (0, 1, 1, 1)], [[0, 1]], [2], [0, 0], 2),
        (3, 0, 2, [(0, 1, 1, 1), (1, 2, 1, 1), (0, 2, 1, 1)], [[0, 1, 2], [0, 1]], [2, 1], [0, 0, 0], 2),
        (3, 0, 2, [(0, 1, 1, 1), (1, 2, 1, 1), (0, 2, 1, 1)], [[0, 1, 2], [0, 1]], [3, 2], [0, 0, 0], 2),
        (3, 0, 2, [(0, 1, 5, 10), (0, 2, 5, 1)], [], [], [0, 0], 5),
        (3, 0, 2, [(0, 1, 5, 1), (1, 2, 5, 1), (0, 2, 5, 100)], [], [], [0, 0, 0], 5),
        (4, 0, 3, [(0, 1, 1, 1), (1, 2, 1, 1), (2, 3, 1, 1), (0, 3, 1, 100)], [], [], [0, 0, 0, 0], 1),
        (2, 0, 1, [(0, 1, 3, 7)], [], [], [4], 3),
        (2, 0, 1, [(0, 1, 3, 7)], [], [], [4], 2),
        (2, 0, 1, [(0, 1, 3, 7)], [], [], [4], 4),
        (2, 0, 1, [(0, 1, 3, 7)], [[0]], [2], [4], 3),
        (2, 0, 1, [(0, 1, 3, 7)], [[0]], [3], [4], 3),
        (2, 0, 1, [(0, 1, 3, 7)], [[0]], [2], [4], 2),
    ]
    for _ in range(15):
        n = rng.choice([2, 3, 4])
        s = 0
        t = n - 1
        edges = []
        for _ in range(rng.randint(0, 4)):
            u = rng.randrange(n)
            v = rng.randrange(n)
            while v == u:
                v = rng.randrange(n)
            edges.append((u, v, rng.randint(0, 2), rng.randint(0, 3)))
        m = len(edges)
        penalties = [rng.randint(0, 2) for _ in range(m)]
        groups = []
        group_capacities = []
        if m >= 2 and rng.random() < 0.5:
            for _ in range(rng.randint(1, 2)):
                group = [i for i in range(m) if rng.random() < 0.5]
                if group:
                    groups.append(group)
                    group_capacities.append(rng.randint(0, 2))
        required_flow = rng.randint(0, 2)
        tuples.append((n, s, t, edges, groups, group_capacities, penalties, required_flow))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 250
        s = 0
        t = n - 1
        edges = []
        for i in range(n - 1):
            edges.append((i, i + 1, 10 ** 9, rng.randint(1, 10 ** 6)))
        for i in range(n - 2):
            edges.append((i, i + 2, 10 ** 9, rng.randint(1, 10 ** 6)))
        for i in range(n - 3):
            edges.append((i, i + 3, 10 ** 9, rng.randint(1, 10 ** 6)))
        while len(edges) < 1200:
            u = rng.randrange(n - 1)
            v = rng.randrange(u + 1, n)
            edges.append((u, v, 10 ** 9, rng.randint(1, 10 ** 6)))
        edges = edges[:1200]
        m = len(edges)
        penalties = [rng.randint(0, 10 ** 6) for _ in range(m)]
        groups = []
        group_capacities = []
        for j in range(1, 41):
            groups.append(list(range(m - j + 1)))
            group_capacities.append(10 ** 12)
        required_flow = 10 ** 9
        tuples.append((n, s, t, edges, groups, group_capacities, penalties, required_flow))
    return tuples
