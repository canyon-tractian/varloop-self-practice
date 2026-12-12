import itertools

SPEC = '''edge_coloring_min_cost_to_meet_list_capacity(n, weights, allowed, capacities, prices)

You are given a path graph with vertices v_0, v_1, ..., v_n and edges e_1, ..., e_n, where edge e_i connects v_{i-1} to v_i. Edges e_i and e_{i+1} are adjacent. There are m colors, numbered 0 through m-1.

Input:
- n: nonnegative integer number of edges.
- weights: list of n positive integers w_i.
- allowed: list of n lists; allowed[i-1] is the nonempty list of colors permitted for edge e_i, with no duplicates.
- capacities: list of m nonnegative integers cap_c, the maximum number of edges that may be assigned color c.
- prices: list of m nonnegative integers p_c, the cost per unit weight of an edge assigned color c.

Assign every edge a color from allowed[i-1] such that:
1. e_i and e_{i+1} receive different colors.
2. For each color c, at most cap_c edges receive color c.

The weighted congestion of an assignment is sum_{i=1..n} w_i * p_{color(e_i)}. Return the minimum weighted congestion over all valid assignments. If no valid assignment exists, return -1.

Limits: 0 <= n <= 2000, 1 <= m <= 3, 1 <= w_i <= 1000000, 0 <= cap_c <= n, 0 <= p_c <= 1000000. The solution must handle the largest inputs in about one second.

Worked example: n=2, weights=[3,4], allowed=[[0,1],[0,1]], capacities=[1,1], prices=[2,5]. Valid assignments are (0,1) with cost 3*2 + 4*5 = 26 and (1,0) with cost 3*5 + 4*2 = 23. Return 23.
'''

ENTRY = "edge_coloring_min_cost_to_meet_list_capacity"


def brute(n, weights, allowed, capacities, prices):
    m = len(capacities)
    best = None
    for assignment in itertools.product(*allowed):
        ok = True
        for i in range(n - 1):
            if assignment[i] == assignment[i + 1]:
                ok = False
                break
        if not ok:
            continue
        counts = [0] * m
        for color in assignment:
            counts[color] += 1
            if counts[color] > capacities[color]:
                ok = False
                break
        if not ok:
            continue
        cost = 0
        for i, color in enumerate(assignment):
            cost += weights[i] * prices[color]
        if best is None or cost < best:
            best = cost
    return -1 if best is None else best


def gen_small(rng):
    cases = [
        (0, [], [], [0], [0]),
        (1, [5], [[0]], [1], [7]),
        (1, [5], [[0]], [0], [7]),
        (2, [1, 2], [[0, 1], [0, 1]], [1, 1], [3, 4]),
        (2, [1, 1], [[0, 1], [0, 1]], [1, 1], [2, 2]),
        (3, [1, 1, 1], [[0, 1], [0, 1], [0, 1]], [2, 1], [1, 100]),
        (3, [1, 1, 1], [[0], [0], [0]], [3], [5]),
        (2, [9, 9], [[0, 1], [0, 1]], [0, 2], [1, 2]),
        (4, [1, 2, 3, 4], [[0, 1], [0, 1], [0, 1], [0, 1]], [2, 2], [1, 1]),
        (2, [1000000, 1000000], [[0, 1], [0, 1]], [1, 1], [1000000, 0]),
    ]
    for _ in range(30):
        m = rng.choice([1, 2, 3])
        n = rng.randint(0, 5)
        weights = [rng.randint(1, 5) for _ in range(n)]
        allowed = []
        for _ in range(n):
            k = rng.randint(1, m)
            allowed.append(rng.sample(list(range(m)), k))
        capacities = [rng.randint(0, n) for _ in range(m)]
        prices = [rng.randint(0, 5) for _ in range(m)]
        cases.append((n, weights, allowed, capacities, prices))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 2000
        m = 3
        weights = [rng.randint(1, 1000000) for _ in range(n)]
        allowed = [[0, 1, 2] for _ in range(n)]
        counts = [0, 0, 0]
        for i in range(n):
            counts[i % 3] += 1
        capacities = counts.copy()
        prices = [rng.randint(0, 1000000) for _ in range(m)]
        cases.append((n, weights, allowed, capacities, prices))
    return cases
