import itertools

SPEC = '''
bipartite_assignment_low_latency(lat, weights, budgets)

You are given a bipartite assignment problem.

- lat is an n by m matrix of nonnegative integers. lat[i][j] is the latency of assigning task i to server j.
- weights is a list of n nonnegative integers. weights[i] is the criticality weight of task i.
- budgets is a list of m nonnegative integers. budgets[j] is the maximum number of tasks server j may take.

Assign every task i in 0..n-1 to exactly one server j in 0..m-1 such that server j receives at most budgets[j] tasks. The cost of assigning task i to server j is weights[i] * lat[i][j]. The bottleneck-critical assignment cost is the maximum cost over all assigned tasks.

Return the minimum possible bottleneck-critical assignment cost. Return 0 when n == 0. Return -1 when no assignment satisfies the budget constraints.

Input limits: 0 <= n, m <= 80, 0 <= lat[i][j] <= 1000, 0 <= weights[i] <= 5, 0 <= budgets[j] <= 2. The solution must handle the largest sizes in about a second.

Worked example:
lat = [[2, 10], [3, 4]]
weights = [2, 1]
budgets = [1, 1]

Task 1 costs 4 on server 0 and 20 on server 1. Task 2 costs 3 on server 0 and 4 on server 1.
Assigning task 1 to server 0 and task 2 to server 1 gives costs [4, 4], bottleneck 4.
The other feasible assignment gives bottleneck 20.
Return 4.
'''

ENTRY = "bipartite_assignment_low_latency"


def brute(lat, weights, budgets):
    n = len(lat)
    m = len(budgets) if n == 0 else len(lat[0])
    best = None
    for assign in itertools.product(range(m), repeat=n):
        counts = [0] * m
        ok = True
        for i, j in enumerate(assign):
            counts[j] += 1
            if counts[j] > budgets[j]:
                ok = False
                break
        if not ok:
            continue
        current = 0
        for i in range(n):
            cost = weights[i] * lat[i][assign[i]]
            if cost > current:
                current = cost
        if best is None or current < best:
            best = current
    return -1 if best is None else best


def gen_small(rng):
    cases = [
        ([], [], []),
        ([], [], [0, 0]),
        ([[7]], [3], [1]),
        ([[7]], [3], [0]),
        ([[1, 2], [3, 4]], [1, 1], [1, 1]),
        ([[5, 5], [5, 5]], [2, 2], [1, 1]),
        ([[0, 9], [9, 0]], [1, 1], [1, 1]),
        ([[1, 2], [2, 1]], [1, 1], [1, 1]),
        ([[1, 2], [3, 4]], [5, 1], [1, 1]),
        ([[1, 2], [3, 4]], [1, 5], [1, 1]),
        ([[1, 2], [3, 4]], [1, 1], [2, 0]),
        ([[1, 2], [3, 4]], [1, 1], [1, 0]),
        ([[1, 2, 3], [4, 5, 6]], [1, 1], [1, 1, 1]),
        ([[10, 0], [0, 10]], [3, 4], [1, 1]),
        ([[2, 2], [2, 2], [2, 2]], [1, 1, 1], [1, 1, 1]),
        ([[1, 2], [3, 4], [5, 6]], [1, 1, 1], [2, 1]),
        ([[1, 2], [3, 4], [5, 6]], [1, 1, 1], [1, 1]),
        ([[0, 0], [0, 0]], [5, 5], [1, 1]),
        ([[9, 9], [9, 9]], [0, 0], [1, 1]),
        ([[100, 1], [1, 100]], [1, 1], [1, 1]),
    ]
    for _ in range(25):
        n = rng.randint(0, 4)
        m = rng.randint(0, 4)
        lat = [[rng.randint(0, 6) for _ in range(m)] for _ in range(n)]
        weights = [rng.randint(0, 3) for _ in range(n)]
        budgets = [rng.randint(0, 2) for _ in range(m)]
        cases.append((lat, weights, budgets))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 80
        m = 80
        lat = [[rng.randint(1, 100) for _ in range(m)] for _ in range(n)]
        weights = [rng.randint(1, 5) for _ in range(n)]
        budgets = [1] * m
        cases.append((lat, weights, budgets))
    return cases
