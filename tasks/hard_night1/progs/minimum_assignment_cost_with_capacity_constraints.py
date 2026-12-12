import itertools

SPEC = '''
minimum_assignment_cost_with_capacity_constraints(costs, right_capacity)

You are given a weighted bipartite assignment problem.

- costs is an n by m list of integers. costs[i][j] is the cost of assigning left item i to right item j.
- A cost equal to 10**9 means the edge is forbidden. All other costs are finite nonnegative integers.
- right_capacity is a list of m integers. Right item j may receive at most right_capacity[j] left items.
- Every left item must be assigned to exactly one right item.
- Return the minimum possible total cost as an integer. Return -1 if no feasible assignment exists.

Input size limits: 0 <= n, m <= 60, 0 <= right_capacity[j] <= 2, and costs entries are either 0..99 or 10**9. The largest tests have n = m = 60 and right_capacity all 1. A correct solution must handle the largest tests in about one second.

Worked example:
costs = [[4, 2], [3, 1]]
right_capacity = [1, 1]
returns 5
because the optimal assignments are left 0 -> right 1 and left 1 -> right 0, or left 0 -> right 0 and left 1 -> right 1, each with total cost 5.
'''

ENTRY = "minimum_assignment_cost_with_capacity_constraints"

def brute(costs, right_capacity):
    if not costs:
        return 0
    INF = 10 ** 9
    n = len(costs)
    m = len(costs[0])
    best = None
    for assignment in itertools.product(range(m), repeat=n):
        counts = [0] * m
        total = 0
        feasible = True
        for i, j in enumerate(assignment):
            cost = costs[i][j]
            if cost == INF:
                feasible = False
                break
            counts[j] += 1
            if counts[j] > right_capacity[j]:
                feasible = False
                break
            total += cost
        if feasible and (best is None or total < best):
            best = total
    if best is None:
        return -1
    return best

def gen_small(rng):
    return [
        ([], []),
        ([], [3]),
        ([[]], []),
        ([[5]], [1]),
        ([[5]], [0]),
        ([[5, 7]], [1, 1]),
        ([[5, 7]], [0, 1]),
        ([[5, 7]], [1, 0]),
        ([[5, 7]], [0, 0]),
        ([[4, 2], [3, 1]], [1, 1]),
        ([[4, 2], [3, 1]], [1, 0]),
        ([[4, 2], [3, 1]], [0, 1]),
        ([[4, 2], [3, 1]], [2, 0]),
        ([[4, 2], [3, 1]], [0, 2]),
        ([[1, 1], [1, 1]], [1, 1]),
        ([[2, 2], [2, 2]], [1, 1]),
        ([[10 ** 9, 5], [5, 10 ** 9]], [1, 1]),
        ([[10 ** 9, 10 ** 9], [5, 5]], [1, 1]),
        ([[1, 10 ** 9], [10 ** 9, 2]], [1, 1]),
        ([[1, 10 ** 9], [10 ** 9, 2]], [0, 1]),
        ([[1, 10 ** 9], [10 ** 9, 2]], [1, 0]),
        ([[1, 2], [2, 1], [3, 3]], [1, 1]),
        ([[1, 2], [2, 1], [3, 3]], [2, 2]),
        ([[5, 1], [1, 5], [2, 2]], [1, 2]),
        ([[1, 2, 3], [4, 5, 6]], [1, 1, 1]),
        ([[1, 2, 3], [4, 5, 6]], [1, 1, 0]),
        ([[1, 2, 3], [4, 5, 6]], [0, 1, 1]),
        ([[1, 2, 3], [4, 5, 6]], [1, 0, 1]),
        ([[10 ** 9, 10 ** 9, 10 ** 9], [10 ** 9, 10 ** 9, 10 ** 9]], [1, 1, 1]),
        ([[0, 0], [0, 0]], [1, 1]),
        ([[100, 100], [100, 100]], [1, 1]),
    ]

def gen_large(rng):
    tuples = []
    for _ in range(3):
        costs = []
        for _ in range(60):
            row = []
            for _ in range(60):
                if rng.random() < 0.05:
                    row.append(10 ** 9)
                else:
                    row.append(rng.randint(0, 99))
            costs.append(row)
        right_capacity = [1] * 60
        tuples.append((costs, right_capacity))
    return tuples
