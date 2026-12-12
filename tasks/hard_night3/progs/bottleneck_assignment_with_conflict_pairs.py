import itertools

SPEC = '''
bottleneck_assignment_with_conflict_pairs(costs, conflicts)

Assign each item to a distinct slot. costs is an n by n list of integers, where costs[i][j] is the cost of assigning item i to slot j. conflicts is a list of unique [i, j] pairs that forbid assigning item i to slot j.

Return a tuple (bottleneck_cost, assignment), where assignment is a list of length n and assignment[i] is the slot assigned to item i. bottleneck_cost is the maximum costs[i][assignment[i]] over all i. The returned assignment must be a valid bijection, must avoid every conflict pair, and must attain the minimum possible bottleneck_cost. If multiple assignments attain the minimum, any of them is acceptable.

Rules:
- n = len(costs); every row of costs has length n.
- 0 <= n <= 150.
- costs entries are integers from 0 to 10^9.
- conflicts contains unique [i, j] pairs with 0 <= i, j < n.
- If n = 0, return (0, []).
- If no valid assignment exists, return (None, None).
- The solution must handle the largest allowed inputs in about one second.

Worked example:
costs = [[4, 2, 7], [3, 8, 5], [6, 1, 9]]
conflicts = [[0, 2]]
return (5, [0, 2, 1])
Here item 0 goes to slot 0 cost 4, item 1 goes to slot 2 cost 5, and item 2 goes to slot 1 cost 1. The bottleneck is 5, and the forbidden item 0 / slot 2 pair is not used.
'''

ENTRY = "bottleneck_assignment_with_conflict_pairs"

def brute(costs, conflicts):
    n = len(costs)
    if n == 0:
        return (0, [])
    forbidden = set(tuple(pair) for pair in conflicts)
    best = None
    best_assignment = None
    for perm in itertools.permutations(range(n)):
        ok = True
        bottleneck = 0
        for i in range(n):
            j = perm[i]
            if (i, j) in forbidden:
                ok = False
                break
            c = costs[i][j]
            if c > bottleneck:
                bottleneck = c
        if ok and (best is None or bottleneck < best):
            best = bottleneck
            best_assignment = list(perm)
    if best is None:
        return (None, None)
    return (best, best_assignment)

def gen_small(rng):
    tuples = [
        ([], []),
        ([[7]], []),
        ([[7]], [[0, 0]]),
        ([[1, 2], [3, 4]], []),
        ([[1, 2], [3, 4]], [[0, 0]]),
        ([[5, 5], [5, 5]], []),
        ([[4, 2, 7], [3, 8, 5], [6, 1, 9]], [[0, 2]]),
        ([[1, 2], [3, 4]], [[0, 0], [0, 1]]),
        ([[10 ** 9, 0], [0, 10 ** 9]], []),
        ([[0, 10 ** 9], [10 ** 9, 0]], []),
        ([[2, 2], [2, 2]], [[0, 0], [1, 1]]),
        ([[1, 9], [9, 1]], [[0, 1], [1, 0]]),
        ([[1, 9], [9, 1]], [[0, 0], [1, 1]]),
        ([[3, 1], [1, 3]], [[0, 0], [1, 1]]),
        ([[2, 5], [5, 2]], [[0, 0], [1, 1]]),
        ([[4, 1, 9], [9, 2, 3], [5, 6, 7]], [[0, 2]]),
        ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], [[0, 0], [1, 1], [2, 2]]),
        ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], [[0, 0], [1, 1], [2, 2], [0, 1], [1, 2], [2, 0]]),
        ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], [[0, 2], [1, 0], [2, 1]]),
        ([[9, 8, 7], [6, 5, 4], [3, 2, 1]], []),
        ([[0, 0, 0], [0, 0, 0], [0, 0, 0]], [[0, 0], [1, 1], [2, 2]]),
        ([[10 ** 9, 10 ** 9, 10 ** 9], [10 ** 9, 10 ** 9, 10 ** 9], [10 ** 9, 10 ** 9, 10 ** 9]], []),
        ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], [[0, 0], [1, 1], [2, 2], [0, 1], [1, 2], [2, 0], [0, 2], [1, 0], [2, 1]]),
        ([[5, 1, 4], [2, 3, 6], [7, 8, 9]], [[0, 0], [1, 1], [2, 2]]),
        ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], [[0, 1], [1, 2], [2, 0]]),
    ]
    for _ in range(10):
        n = rng.randint(0, 4)
        costs = [[rng.randint(0, 20) for _ in range(n)] for _ in range(n)]
        conflicts = []
        for i in range(n):
            for j in range(n):
                if rng.random() < 0.2:
                    conflicts.append([i, j])
        tuples.append((costs, conflicts))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 150
        costs = [[rng.randint(0, 10 ** 6) for _ in range(n)] for _ in range(n)]
        conflicts = []
        seen = set()
        while len(conflicts) < 40:
            pair = [rng.randint(0, n - 1), rng.randint(0, n - 1)]
            key = tuple(pair)
            if key not in seen:
                seen.add(key)
                conflicts.append(pair)
        tuples.append((costs, conflicts))
    return tuples
