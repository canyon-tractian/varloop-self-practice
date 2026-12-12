import itertools

SPEC = '''
bipartite_assignment_with_xor_latency(n, m, cost, left_cap, right_cap, xor_goal)

You are given n left items indexed 0..n-1 and m right items indexed 0..m-1.
cost[i][j] is the nonnegative integer latency of pairing left i with right j.
left_cap[i] is the maximum number of times left item i may be used.
right_cap[j] is the maximum number of times right item j may be used.
xor_goal[i][j] is 0 or 1. A pair (i, j) is xor-valid iff ((i ^ j) & 1) == xor_goal[i][j], where ^ is bitwise xor of the 0-based indices.

Choose a set of xor-valid pairs such that every left item is used at least once,
left item i is used at most left_cap[i] times, and right item j is used at most
right_cap[j] times. Minimize the sum of cost[i][j] over chosen pairs.

Return a tuple (total_cost, pairs), where pairs is a list of [i, j] lists sorted
by i then j. If no feasible set exists, return None.

Limits: n and m are at most 64. cost values are nonnegative integers.
left_cap[i] is between 0 and m, right_cap[j] is between 0 and n, and
xor_goal entries are 0 or 1. The solution must handle the largest sizes in about
a second.

Worked example:
bipartite_assignment_with_xor_latency(
    2, 2,
    [[1, 100], [100, 2]],
    [1, 1],
    [1, 1],
    [[0, 1], [1, 0]]
)
returns (3, [[0, 0], [1, 1]]).
'''

ENTRY = "bipartite_assignment_with_xor_latency"


def brute(n, m, cost, left_cap, right_cap, xor_goal):
    allowed = []
    for i in range(n):
        for j in range(m):
            if ((i ^ j) & 1) == xor_goal[i][j]:
                allowed.append((i, j))

    best_cost = None
    best_pairs = None
    for size in range(0, len(allowed) + 1):
        for combo in itertools.combinations(allowed, size):
            used_left = [0] * n
            used_right = [0] * m
            total = 0
            ok = True
            for i, j in combo:
                used_left[i] += 1
                used_right[j] += 1
                total += cost[i][j]
                if used_left[i] > left_cap[i] or used_right[j] > right_cap[j]:
                    ok = False
                    break
            if not ok:
                continue
            if any(used_left[i] < 1 for i in range(n)):
                continue
            if best_cost is None or total < best_cost:
                best_cost = total
                best_pairs = [list(pair) for pair in combo]

    if best_cost is None:
        return None
    return (best_cost, best_pairs)


def gen_small(rng):
    cases = [
        (0, 0, [], [], [], []),
        (0, 2, [], [], [1, 1], []),
        (2, 0, [[], []], [1, 1], [], [[], []]),
        (1, 1, [[7]], [1], [1], [[0]]),
        (1, 1, [[7]], [1], [1], [[1]]),
        (1, 2, [[3, 9]], [1], [1, 1], [[0, 1]]),
        (2, 2, [[1, 2], [3, 4]], [1, 1], [1, 1], [[0, 1], [1, 0]]),
        (2, 2, [[5, 5], [5, 5]], [2, 2], [2, 2], [[0, 0], [0, 0]]),
        (3, 3, [[1, 2, 3], [4, 5, 6], [7, 8, 9]], [1, 1, 1], [1, 1, 1],
         [[0, 1, 0], [1, 0, 1], [0, 1, 0]]),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 3)
        m = rng.randint(0, 3)
        cost = [[rng.randint(0, 20) for _ in range(m)] for _ in range(n)]
        left_cap = [rng.randint(0, 2) for _ in range(n)]
        right_cap = [rng.randint(0, 2) for _ in range(m)]
        xor_goal = [[rng.randint(0, 1) for _ in range(m)] for _ in range(n)]
        cases.append((n, m, cost, left_cap, right_cap, xor_goal))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 64
        m = 64
        cost = [[rng.randint(0, 100) for _ in range(m)] for _ in range(n)]
        left_cap = [1] * n
        right_cap = [1] * m
        xor_goal = [[(i ^ j) & 1 for j in range(m)] for i in range(n)]
        cases.append((n, m, cost, left_cap, right_cap, xor_goal))
    return cases
