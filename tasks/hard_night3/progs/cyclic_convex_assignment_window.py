import itertools

SPEC = '''
cyclic_convex_assignment_window

Function signature:
    cyclic_convex_assignment_window(n, m, cost, forbidden)

Input:
    n: number of people, 0 <= n <= 120.
    m: number of integer labels available, n <= m <= 150.
    cost: list of n lists, each of length m, containing nonnegative integer pair costs.
    forbidden: list of [i, j] pairs that person i may not be assigned label j.

Task:
    Choose n distinct labels from 0, 1, ..., m-1, one for each person, avoiding every forbidden pair.
    The cost of an assignment is the maximum cost among the chosen person-label pairs.
    Return the minimum possible assignment cost.
    If no valid assignment exists, return None.
    If n == 0, return 0.

Rules:
    Labels are distinct across people.
    Forbidden pairs are never allowed.
    Return a plain integer or None.

Limits:
    n <= 120, m <= 150, cost values are between 0 and 10^9.
    A correct solution must handle the largest inputs in about one second.

Worked example:
    n = 2, m = 3
    cost = [[4, 1, 3], [2, 5, 6]]
    forbidden = [[0, 1]]
    Valid assignments include person 0 -> label 2 and person 1 -> label 0, with costs 3 and 2,
    so the maximum cost is 3. This is optimal.
    Return 3.
'''

ENTRY = "cyclic_convex_assignment_window"

def brute(n, m, cost, forbidden):
    if n == 0:
        return 0
    forb = set((i, j) for i, j in forbidden)
    best = None
    for perm in itertools.permutations(range(m), n):
        ok = True
        cur = 0
        for i in range(n):
            j = perm[i]
            if (i, j) in forb:
                ok = False
                break
            c = cost[i][j]
            if c > cur:
                cur = c
        if ok:
            if best is None or cur < best:
                best = cur
    return best

def gen_small(rng):
    cases = [
        (0, 0, [], []),
        (0, 3, [], []),
        (1, 1, [[5]], []),
        (1, 1, [[7]], [[0, 0]]),
        (1, 3, [[9, 2, 5]], [[0, 2]]),
        (2, 2, [[1, 2], [3, 4]], []),
        (2, 2, [[1, 2], [2, 1]], [[0, 0], [1, 1]]),
        (2, 2, [[1, 2], [3, 4]], [[0, 0], [0, 1], [1, 0], [1, 1]]),
        (2, 3, [[4, 1, 3], [2, 5, 6]], [[0, 1]]),
        (3, 3, [[1, 2, 3], [4, 5, 6], [7, 8, 9]], []),
        (3, 4, [[0, 9, 9, 9], [9, 0, 9, 9], [9, 9, 0, 9]], []),
        (4, 4, [[5, 5, 5, 5], [5, 5, 5, 5], [5, 5, 5, 5], [5, 5, 5, 5]], []),
        (2, 2, [[10 ** 9, 10 ** 9], [10 ** 9, 10 ** 9]], []),
        (3, 3, [[0, 1, 2], [2, 1, 0], [1, 0, 1]], [[0, 1], [1, 2]]),
        (1, 4, [[3, 1, 4, 1]], [[0, 1], [0, 3]]),
    ]
    while len(cases) < 28:
        n = rng.randint(0, 3)
        m = rng.randint(0, 2) if n == 0 else rng.randint(n, n + 2)
        cost = [[rng.randint(0, 5) for _ in range(m)] for _ in range(n)]
        forb = []
        for i in range(n):
            for j in range(m):
                if rng.random() < 0.15:
                    forb.append([i, j])
        cases.append((n, m, cost, forb))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 120
        m = 150
        cost = [[rng.randint(0, 1000) for _ in range(m)] for _ in range(n)]
        forb = []
        for _ in range(40):
            i = rng.randrange(n)
            j = rng.randrange(m)
            if i == j:
                continue
            pair = [i, j]
            if pair not in forb:
                forb.append(pair)
        cases.append((n, m, cost, forb))
    return cases
