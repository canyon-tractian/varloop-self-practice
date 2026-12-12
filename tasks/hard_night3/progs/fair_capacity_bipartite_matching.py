SPEC = '''
fair_capacity_bipartite_matching(left_budgets, right_budgets, latency)

You are given a complete bipartite graph between left vertices 0..n-1 and right vertices 0..n-1.
latency[i][j] is the nonnegative integer latency of edge (i, j).
left_budgets[i] and right_budgets[j] are nonnegative integer budgets for left vertex i and right vertex j.

A perfect matching is a permutation pi of range(n), selecting edge (i, pi[i]) for every i.
It is feasible iff, for every i,
    latency[i][pi[i]] <= left_budgets[i]
    latency[i][pi[i]] <= right_budgets[pi[i]].

Return the minimum possible value of max_i latency[i][pi[i]] over all feasible perfect matchings.
Return None if no feasible perfect matching exists, and None for n == 0.

Input limits: 0 <= n <= 200; budgets and latencies are nonnegative integers.
The solution must handle n = 200 in about one second.

Worked example:
    left_budgets = [5, 5]
    right_budgets = [5, 5]
    latency = [[3, 1], [2, 4]]
    returns 2
    because pi = [1, 0] selects edges (0, 1) with latency 1 and (1, 0) with latency 2,
    giving maximum latency 2.
'''

ENTRY = "fair_capacity_bipartite_matching"

def brute(left_budgets, right_budgets, latency):
    n = len(left_budgets)
    if n == 0:
        return None
    best = None
    for perm in itertools.permutations(range(n)):
        ok = True
        current_max = 0
        for i, j in enumerate(perm):
            l = latency[i][j]
            if l > left_budgets[i] or l > right_budgets[j]:
                ok = False
                break
            if l > current_max:
                current_max = l
        if ok and (best is None or current_max < best):
            best = current_max
    return best

def gen_small(rng):
    tuples = [
        ([], [], []),
        ([10], [10], [[7]]),
        ([5], [10], [[7]]),
        ([10], [5], [[7]]),
        ([5, 5], [5, 5], [[1, 2], [2, 1]]),
        ([1, 1], [1, 1], [[2, 2], [2, 2]]),
        ([0, 0], [0, 0], [[0, 5], [5, 0]]),
        ([3, 3], [3, 3], [[0, 0], [0, 0]]),
        ([2, 2, 2], [2, 2, 2], [[1, 2, 3], [3, 1, 2], [2, 3, 1]]),
        ([1, 1, 1], [1, 1, 1], [[1, 2, 1], [2, 1, 2], [1, 2, 1]]),
    ]
    for _ in range(22):
        n = rng.randint(1, 4)
        left_budgets = [rng.randint(0, 5) for _ in range(n)]
        right_budgets = [rng.randint(0, 5) for _ in range(n)]
        latency = [[rng.randint(0, 5) for _ in range(n)] for _ in range(n)]
        tuples.append((left_budgets, right_budgets, latency))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 200
        left_budgets = [100] * n
        right_budgets = [100] * n
        latency = [[rng.randint(1, 100) for _ in range(n)] for _ in range(n)]
        tuples.append((left_budgets, right_budgets, latency))
    return tuples
