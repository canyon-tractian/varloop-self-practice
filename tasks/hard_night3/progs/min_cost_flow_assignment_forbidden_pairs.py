SPEC = '''
min_cost_flow_assignment_forbidden_pairs(n, m, cost, forbidden, capacities)

Assign n jobs to m machines minimizing total cost.

Arguments:
- n: number of jobs, 0 <= n <= 150.
- m: number of machines, 0 <= m <= 150.
- cost: n rows, each with m nonnegative integers; cost[j][i] is the cost of assigning job j to machine i.
- forbidden: list of [j, i] pairs that may not be used. Indices are 0-based.
- capacities: list of m integers, 0 <= capacities[i] <= 3; machine i may receive at most capacities[i] jobs.

Rules:
- Every job must be assigned to exactly one machine.
- A forbidden pair (j, i) cannot be used.
- Machine i receives at most capacities[i] jobs.
- Return the minimum possible sum of cost[j][assigned machine of j], as an integer.
- Return None if no valid assignment exists.

Limits:
- n, m <= 150.
- Costs are integers from 0 to 10**6.
- Capacities are integers from 0 to 3.
- The solution must handle the largest sizes in about one second.

Worked example:
min_cost_flow_assignment_forbidden_pairs(
    2, 2,
    [[4, 2], [3, 5]],
    [[0, 0]],
    [1, 1]
)
returns 5.

Reason: job 0 cannot use machine 0, so it uses machine 1 at cost 2. Machine 1 is then full, so job 1 uses machine 0 at cost 3. Total cost is 2 + 3 = 5.
'''

ENTRY = "min_cost_flow_assignment_forbidden_pairs"

def brute(n, m, cost, forbidden, capacities):
    if n == 0:
        return 0
    forbidden_set = set(tuple(pair) for pair in forbidden)
    cap = list(capacities)
    allowed = []
    for j in range(n):
        row = [i for i in range(m) if (j, i) not in forbidden_set]
        if not row:
            return None
        allowed.append(row)

    order = sorted(range(n), key=lambda j: len(allowed[j]))
    used = [0] * m
    assignment = [None] * n
    best = [None]

    def rec(idx):
        if idx == n:
            total = 0
            for j in range(n):
                total += cost[j][assignment[j]]
            if best[0] is None or total < best[0]:
                best[0] = total
            return
        j = order[idx]
        for i in allowed[j]:
            if used[i] >= cap[i]:
                continue
            used[i] += 1
            assignment[j] = i
            rec(idx + 1)
            used[i] -= 1
            assignment[j] = None

    rec(0)
    return best[0]

def gen_small(rng):
    cases = [
        (0, 0, [], [], []),
        (1, 1, [[0]], [], [1]),
        (1, 2, [[7, 3]], [], [1, 1]),
        (1, 2, [[7, 3]], [[0, 1]], [1, 1]),
        (2, 2, [[1, 2], [3, 4]], [], [1, 1]),
        (2, 2, [[1, 2], [3, 4]], [[0, 0]], [1, 1]),
        (2, 2, [[5, 5], [5, 5]], [], [1, 1]),
        (2, 2, [[9, 1], [1, 9]], [[0, 1], [1, 0]], [1, 1]),
        (2, 3, [[2, 4, 6], [7, 8, 9]], [], [1, 1, 1]),
        (3, 2, [[1, 2], [3, 4], [5, 6]], [], [1, 1]),
        (1, 2, [[10, 20]], [[0, 0], [0, 1]], [1, 1]),
        (2, 2, [[1, 2], [3, 4]], [], [0, 0]),
        (2, 2, [[10**6, 0], [0, 10**6]], [], [1, 1]),
        (4, 2, [[1, 2], [3, 4], [5, 6], [7, 8]], [], [2, 2]),
        (3, 3, [[1, 9, 9], [9, 2, 9], [9, 9, 3]], [], [1, 1, 1]),
        (2, 2, [[8, 1], [1, 8]], [[0, 1], [1, 0]], [1, 1]),
    ]
    while len(cases) < 30:
        n = rng.randint(1, 4)
        m = rng.randint(1, 3)
        cost = [[rng.randint(0, 20) for _ in range(m)] for _ in range(n)]
        forbidden = []
        for j in range(n):
            for i in range(m):
                if rng.random() < 0.15:
                    forbidden.append([j, i])
        capacities = [rng.randint(1, 2) for _ in range(m)]
        cases.append((n, m, cost, forbidden, capacities))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 150
        m = 150
        cost = [[rng.randint(0, 1000) for _ in range(m)] for _ in range(n)]
        capacities = [2] * m
        forbidden = []
        cases.append((n, m, cost, forbidden, capacities))
    return cases
