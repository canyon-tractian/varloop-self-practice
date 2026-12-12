import itertools

SPEC = '''
min_cost_scheduler_with_precedence_and_xor_bonus(weights, colors, precedence, bonus)

You are given n tasks with 0-based indices 0..n-1. Task i has a nonnegative integer weight weights[i] and a binary color colors[i] in {0, 1}. Assign every task to exactly one distinct slot 1..n, one task per slot, in increasing slot order.

Precedence: precedence is a list of [u, v] meaning task u must be scheduled before task v. The precedence relation is acyclic.

Objective: minimize
    sum_{i=0}^{n-1} weights[i] * slot(i)
    - bonus * (number of adjacent slot pairs (k, k+1), 1 <= k < n, whose assigned tasks have equal colors)
where slot(i) is the slot assigned to task i. Equal binary colors are equivalent to xor of the two colors being 0.

Return the minimum objective as an integer. If n = 0, return 0.

Input limits: 0 <= n <= 14; weights are integers 0..10^9; colors are 0 or 1; precedence contains at most n*(n-1)/2 edges and is acyclic; bonus is an integer 0..10^9. A solution must handle all three largest cases in about one second.

Worked example: weights=[3, 1, 2], colors=[0, 1, 0], precedence=[[0, 2]], bonus=5.
The optimal assignment is task 0 -> slot 1, task 2 -> slot 2, task 1 -> slot 3.
Weighted delay = 3*1 + 2*2 + 1*3 = 10.
The adjacent slots 1 and 2 have colors 0 and 0, giving one equal-color adjacent pair, so subtract 5.
Return 5.
'''

ENTRY = "min_cost_scheduler_with_precedence_and_xor_bonus"

def brute(weights, colors, precedence, bonus):
    n = len(weights)
    if n == 0:
        return 0
    best = None
    for perm in itertools.permutations(range(n)):
        slot = [0] * n
        for pos, task in enumerate(perm, start=1):
            slot[task] = pos
        ok = True
        for u, v in precedence:
            if slot[u] >= slot[v]:
                ok = False
                break
        if not ok:
            continue
        objective = 0
        for task in range(n):
            objective += weights[task] * slot[task]
        equal_adjacent = 0
        for k in range(n - 1):
            if colors[perm[k]] == colors[perm[k + 1]]:
                equal_adjacent += 1
        objective -= bonus * equal_adjacent
        if best is None or objective < best:
            best = objective
    return best

def gen_small(rng):
    cases = [
        ([], [], [], 0),
        ([], [], [], 7),
        ([10], [0], [], 3),
        ([10], [1], [], 3),
        ([5, 7], [0, 1], [], 2),
        ([5, 7], [0, 0], [], 2),
        ([5, 7], [0, 0], [], 0),
        ([1, 2, 3], [0, 1, 0], [], 4),
        ([1, 2, 3], [0, 0, 0], [], 10),
        ([1, 2, 3], [0, 1, 1], [], 10),
        ([4, 4, 4], [0, 1, 0], [], 1),
        ([2, 2], [1, 1], [], 100),
        ([3, 1, 2], [0, 1, 0], [[0, 1]], 5),
        ([3, 1, 2], [0, 1, 0], [[1, 0]], 5),
        ([3, 1, 2], [0, 1, 0], [[0, 2], [1, 2]], 5),
        ([3, 1, 2], [0, 1, 0], [[0, 1], [1, 2]], 5),
        ([1, 1, 1, 1], [0, 1, 0, 1], [], 7),
        ([1, 1, 1, 1], [0, 0, 0, 0], [], 7),
        ([9, 8, 7, 6], [0, 1, 0, 1], [[0, 3], [1, 2]], 3),
        ([9, 8, 7, 6], [1, 0, 1, 0], [[0, 3], [1, 2]], 3),
        ([100, 1, 100, 1], [0, 1, 0, 1], [], 50),
        ([100, 1, 100, 1], [0, 0, 0, 0], [], 50),
        ([5, 5, 5, 5], [0, 1, 1, 0], [[0, 3]], 9),
        ([2, 4, 6, 8], [0, 1, 0, 1], [[0, 1], [2, 3]], 11),
        ([3, 1, 2], [0, 1, 0], [[0, 2]], 5),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 4)
        weights = [rng.randint(0, 20) for _ in range(n)]
        colors = [rng.randint(0, 1) for _ in range(n)]
        precedence = []
        for i in range(n):
            for j in range(i + 1, n):
                if rng.random() < 0.25:
                    precedence.append([i, j])
        bonus = rng.randint(0, 20)
        cases.append((weights, colors, precedence, bonus))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 14
        weights = [rng.randint(1, 10 ** 9) for _ in range(n)]
        colors = [rng.randint(0, 1) for _ in range(n)]
        precedence = []
        for i in range(n):
            for j in range(i + 1, n):
                if rng.random() < 0.08:
                    precedence.append([i, j])
        bonus = rng.randint(0, 10 ** 9)
        cases.append((weights, colors, precedence, bonus))
    return cases
