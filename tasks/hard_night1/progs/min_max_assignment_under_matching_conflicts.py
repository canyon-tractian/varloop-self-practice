import itertools

SPEC = '''
min_max_assignment_under_matching_conflicts

Signature:
min_max_assignment_under_matching_conflicts(left, right, cost, conflicts)

Given left and right sets of equal size n, a square integer cost matrix cost where cost[i][j] is the cost of assigning left item i to right item j, and conflict constraints conflicts naming incompatible ordered pairs [i, j], find a perfect assignment: a bijection f from left indices to right indices such that (i, f(i)) is never in conflicts.

The bottleneck cost of an assignment is max_i cost[i][f(i)]. Return the minimum bottleneck cost over all feasible perfect assignments. Return None if no feasible perfect assignment exists. If both left and right are empty, return 0.

Rules:
- left and right have the same length n.
- cost is an n by n list of lists of integers.
- conflicts contains valid 0-based ordered index pairs [i, j].
- Indices are 0-based.
- The assignment must use every right item exactly once.
- Return an integer bottleneck cost, or None.

Input size limits:
- 0 <= n <= 200.
- cost values are integers between 0 and 1000000000.
- conflicts has at most 2000 entries.
- A correct solution must handle the largest sizes in about one second.

Worked example:
left = ["a", "b"]
right = ["x", "y"]
cost = [[5, 1], [2, 3]]
conflicts = [[0, 1]]

The only feasible perfect assignment is a -> x and b -> y, because a -> y is forbidden. Its bottleneck cost is max(cost[0][0], cost[1][1]) = max(5, 3) = 5. Return 5.
'''

ENTRY = "min_max_assignment_under_matching_conflicts"

def brute(left, right, cost, conflicts):
    n = len(left)
    if n == 0:
        return 0
    if len(right) != n:
        return None
    if len(cost) != n:
        return None
    for row in cost:
        if len(row) != n:
            return None
    forbidden = set()
    for pair in conflicts:
        i = int(pair[0])
        j = int(pair[1])
        if i < 0 or j < 0 or i >= n or j >= n:
            return None
        forbidden.add((i, j))
    best = None
    for perm in itertools.permutations(range(n)):
        bottleneck = 0
        feasible = True
        for i in range(n):
            j = perm[i]
            if (i, j) in forbidden:
                feasible = False
                break
            if cost[i][j] > bottleneck:
                bottleneck = cost[i][j]
        if feasible:
            if best is None or bottleneck < best:
                best = bottleneck
    return best

def gen_small(rng):
    cases = [
        ([], [], [], []),
        (["a"], ["x"], [[7]], []),
        (["a"], ["x"], [[7]], [[0, 0]]),
        (["a", "b"], ["x", "y"], [[1, 2], [3, 4]], []),
        (["a", "b"], ["x", "y"], [[5, 5], [5, 5]], []),
        (["a", "b"], ["x", "y"], [[0, 1000000000], [1000000000, 0]], []),
        (["a", "b"], ["x", "y"], [[5, 1], [2, 3]], [[0, 1]]),
        (["a", "b"], ["x", "y"], [[1, 2], [3, 4]], [[0, 0], [0, 1]]),
        (["a", "b"], ["x", "y"], [[9, 8], [7, 6]], [[0, 0], [1, 1]]),
        (["a", "b", "c"], ["x", "y", "z"], [[1, 2, 3], [4, 5, 6], [7, 8, 9]], []),
        (["a", "b", "c"], ["x", "y", "z"], [[1, 2, 3], [4, 5, 6], [7, 8, 9]], [[0, 0], [1, 1], [2, 2]]),
        (["a", "b", "c"], ["x", "y", "z"], [[2, 2, 2], [2, 2, 2], [2, 2, 2]], [[0, 0], [1, 1], [2, 2]]),
        (["a", "b", "c", "d"], ["x", "y", "z", "w"], [[1, 9, 9, 9], [9, 2, 9, 9], [9, 9, 3, 9], [9, 9, 9, 4]], []),
        (["a", "b", "c", "d"], ["x", "y", "z", "w"], [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]], [[0, 0], [1, 1], [2, 2], [3, 3]]),
    ]
    while len(cases) < 30:
        n = rng.choice([1, 2, 3, 4])
        left = ["L%d" % i for i in range(n)]
        right = ["R%d" % i for i in range(n)]
        cost = [[rng.randint(0, 20) for _ in range(n)] for _ in range(n)]
        conflicts = []
        for i in range(n):
            for j in range(n):
                if rng.random() < 0.15:
                    conflicts.append([i, j])
        cases.append((left, right, cost, conflicts))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200
        left = ["L%d" % i for i in range(n)]
        right = ["R%d" % i for i in range(n)]
        cost = [[rng.randint(0, 1000) for _ in range(n)] for _ in range(n)]
        conflicts = []
        seen = set()
        for _ in range(40):
            i = rng.randrange(n)
            j = rng.randrange(n)
            if (i, j) not in seen:
                seen.add((i, j))
                conflicts.append([i, j])
        cases.append((left, right, cost, conflicts))
    return cases
