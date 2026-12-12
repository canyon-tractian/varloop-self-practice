import itertools

SPEC = '''
minimum_weight_assignment_forbidden_slots_hall(n, m, cap_left, cap_right, forbidden, weights)

Compute an integer feasible weighted bipartite assignment under per-side capacities and forbidden slots, after Hall-type feasibility checks.

Arguments:
- n: number of left vertices, indexed 0..n-1.
- m: number of right vertices, indexed 0..m-1.
- cap_left: list of n integers, the maximum total amount any left vertex may send.
- cap_right: list of m integers, the maximum total amount any right vertex may receive.
- forbidden: list of [i, j] pairs that may not carry flow.
- weights: list of n lists of m integers; weights[i][j] is the cost of one unit of flow from left i to right j.

Rules:
- Flow x[i][j] is a nonnegative integer.
- For every i, sum_j x[i][j] <= cap_left[i].
- For every j, sum_i x[i][j] <= cap_right[j].
- x[i][j] = 0 for every forbidden [i, j].
- The objective is minimize sum_{i,j} weights[i][j] * x[i][j].
- If no feasible integer flow exists, return (False, None, []).
- Otherwise return (True, cost, assignment), where cost is the minimized integer objective value and assignment is a list of [i, j, amount] triples for positive x[i][j], sorted by i then j.

Input size limits:
- n and m are at most 70.
- cap_left and cap_right are 0 or 1.
- forbidden contains unique 0-based pairs.
- weights are integers.
- A solution must handle the largest sizes in about one second.

Worked example:
minimum_weight_assignment_forbidden_slots_hall(2, 2, [1, 1], [1, 1], [[0, 0]], [[1, 2], [3, 4]])
returns (True, 5, [[0, 1, 1], [1, 0, 1]])
because left 0 can only use right 1 and left 1 can use right 0, giving cost 2 + 3 = 5.
'''

ENTRY = "minimum_weight_assignment_forbidden_slots_hall"

def brute(n, m, cap_left, cap_right, forbidden, weights):
    forbidden_set = set((int(i), int(j)) for i, j in forbidden)
    ranges = []
    for i in range(n):
        for j in range(m):
            if (i, j) in forbidden_set:
                ranges.append([0])
            else:
                ranges.append(list(range(0, min(cap_left[i], cap_right[j]) + 1)))

    best_cost = None
    best_assignment = None
    for vals in itertools.product(*ranges):
        x = [[0 for _ in range(m)] for _ in range(n)]
        idx = 0
        ok = True
        for i in range(n):
            row_sum = 0
            for j in range(m):
                v = vals[idx]
                idx += 1
                x[i][j] = v
                row_sum += v
            if row_sum > cap_left[i]:
                ok = False
                break
        if not ok:
            continue
        for j in range(m):
            col_sum = 0
            for i in range(n):
                col_sum += x[i][j]
            if col_sum > cap_right[j]:
                ok = False
                break
        if not ok:
            continue
        cost = 0
        for i in range(n):
            for j in range(m):
                cost += weights[i][j] * x[i][j]
        if best_cost is None or cost < best_cost:
            best_cost = cost
            best_assignment = [[i, j, x[i][j]] for i in range(n) for j in range(m) if x[i][j] > 0]

    if best_cost is None:
        return (False, None, [])
    return (True, best_cost, best_assignment)

def gen_small(rng):
    tuples = [
        (0, 0, [], [], [], []),
        (0, 2, [], [1, 1], [], []),
        (2, 0, [1, 1], [], [], []),
        (1, 1, [1], [1], [], [[5]]),
        (1, 1, [1], [1], [[0, 0]], [[5]]),
        (1, 1, [0], [1], [], [[5]]),
        (1, 1, [1], [0], [], [[5]]),
        (2, 1, [1, 1], [1], [], [[3], [4]]),
        (2, 1, [1, 1], [2], [], [[3], [4]]),
        (1, 2, [1], [1, 1], [], [[3, 4]]),
        (1, 2, [2], [1, 1], [], [[3, 4]]),
        (2, 2, [1, 1], [1, 1], [], [[1, 2], [3, 4]]),
        (2, 2, [1, 1], [1, 1], [[0, 0]], [[1, 2], [3, 4]]),
        (2, 2, [1, 1], [1, 1], [[0, 0], [1, 1]], [[1, 2], [3, 4]]),
        (2, 2, [1, 1], [1, 1], [[0, 1], [1, 0]], [[1, 2], [3, 4]]),
        (2, 2, [1, 1], [1, 1], [[0, 0], [0, 1], [1, 0]], [[1, 2], [3, 4]]),
        (3, 3, [1, 1, 1], [1, 1, 1], [], [[1, 2, 3], [4, 5, 6], [7, 8, 9]]),
        (2, 1, [1, 1], [1], [], [[1], [2]]),
        (2, 2, [1, 1], [1, 1], [[0, 1], [1, 1]], [[1, 9], [2, 9]]),
        (2, 2, [1, 1], [1, 1], [], [[1, 1], [1, 1]]),
        (1, 1, [1], [1], [], [[10 ** 9]]),
        (1, 1, [1], [1], [], [[-5]]),
        (2, 2, [1, 1], [1, 1], [], [[0, 0], [0, 0]]),
        (1, 1, [2], [2], [], [[7]]),
        (3, 3, [1, 1, 1], [1, 1, 1], [[0, 1], [1, 0]], [[1, 2, 3], [4, 5, 6], [7, 8, 9]]),
    ]
    for _ in range(10):
        n = rng.randint(0, 2)
        m = rng.randint(0, 2)
        cap_left = [rng.randint(0, 2) for _ in range(n)]
        cap_right = [rng.randint(0, 2) for _ in range(m)]
        forbidden = []
        for i in range(n):
            for j in range(m):
                if rng.random() < 0.25:
                    forbidden.append([i, j])
        weights = [[rng.randint(-5, 5) for _ in range(m)] for _ in range(n)]
        tuples.append((n, m, cap_left, cap_right, forbidden, weights))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 70
        m = 70
        cap_left = [1] * n
        cap_right = [1] * m
        forbidden = []
        for i in range(n):
            for j in range(m):
                if rng.random() < 0.08:
                    forbidden.append([i, j])
        weights = [[rng.randint(-100, 100) for _ in range(m)] for _ in range(n)]
        tuples.append((n, m, cap_left, cap_right, forbidden, weights))
    return tuples
