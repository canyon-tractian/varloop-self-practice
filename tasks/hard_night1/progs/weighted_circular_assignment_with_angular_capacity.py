import itertools

SPEC = '''
Task: weighted_circular_assignment_with_angular_capacity(item_angles, slot_angles, cost, window, quota)

Inputs:
- item_angles: list of n ints in [0, 359].
- slot_angles: list of m ints in [0, 359].
- cost: list of n lists of m ints in [-100, 100]; cost[i][j] is the cost of assigning item i to slot j.
- window: list of n ints in [0, 180]; item i may use slot j only if the circular angular distance between item_angles[i] and slot_angles[j] is at most window[i].
- quota: list of m ints in [0, 2]; slot j may hold at most quota[j] assigned items.
- n and m are at most 60. The solution must handle n = m = 60 in about a second.

Circular distance: d(a, b) = min(abs(a - b), 360 - abs(a - b)).

Rules:
- Each item is assigned to at most one slot.
- Each slot j receives at most quota[j] items.
- An item that cannot be assigned is overflow.
- Return exactly the tuple (overflow, total_cost, assignment).
- overflow is the number of unassigned items.
- total_cost is the sum of cost[i][j] over assigned item-slot pairs only.
- assignment is a list of length n containing slot indices for assigned items and -1 for unassigned items.
- Objective: first minimize overflow, then minimize total_cost, then choose the lexicographically smallest assignment. For tie-breaking, -1 is treated as m, i.e. after every valid slot index.

Worked example:
weighted_circular_assignment_with_angular_capacity([10, 200], [20, 190], [[5, 9], [7, 2]], [15, 15], [1, 1])
returns (0, 7, [0, 1]).
'''

ENTRY = "weighted_circular_assignment_with_angular_capacity"


def brute(item_angles, slot_angles, cost, window, quota):
    n = len(item_angles)
    m = len(slot_angles)
    best = None
    for combo in itertools.product(range(m + 1), repeat=n):
        assignment = [-1 if x == m else x for x in combo]
        counts = [0] * m
        total = 0
        valid = True
        for i in range(n):
            j = assignment[i]
            if j == -1:
                continue
            d = abs(item_angles[i] - slot_angles[j])
            if d > 180:
                d = 360 - d
            if d > window[i]:
                valid = False
                break
            counts[j] += 1
            if counts[j] > quota[j]:
                valid = False
                break
            total += cost[i][j]
        if not valid:
            continue
        overflow = 0
        key = []
        for x in assignment:
            if x == -1:
                overflow += 1
                key.append(m)
            else:
                key.append(x)
        candidate = (overflow, total, tuple(key))
        if best is None or candidate < best:
            best = candidate
    overflow, total, key = best
    assignment = [-1 if x == m else x for x in key]
    return (overflow, total, assignment)


def gen_small(rng):
    cases = [
        ([], [], [], [], []),
        ([], [10, 20], [], [], [1, 1]),
        ([10, 20], [], [[], []], [5, 5], []),
        ([0], [0], [[3]], [10], [1]),
        ([0], [100], [[3]], [10], [1]),
        ([0], [0], [[3]], [10], [0]),
        ([45], [45], [[7]], [0], [1]),
        ([45], [46], [[7]], [0], [1]),
        ([0], [180], [[9]], [180], [1]),
        ([0, 180], [0, 180], [[1, 2], [2, 1]], [10, 10], [1, 1]),
        ([0, 0], [0, 0], [[5, 5], [5, 5]], [10, 10], [1, 1]),
        ([0, 0], [0], [[4, 4], [4, 4]], [10, 10], [2]),
        ([0, 0], [0], [[4, 4], [4, 4]], [10, 10], [1]),
        ([0], [0], [[-5]], [10], [1]),
        ([0], [170], [[1]], [180], [1]),
        ([0], [181], [[1]], [179], [1]),
        ([0], [181], [[1]], [178], [1]),
        ([0, 0], [0], [[1, 1], [1, 1]], [0, 0], [1]),
        ([0], [0, 10], [[5, 2]], [10], [1, 1]),
        ([0], [100, 200], [[1, 2]], [10], [1, 1]),
        ([0], [0], [[9]], [10], [0]),
        ([359], [0], [[6]], [1], [1]),
        ([0], [359], [[6]], [1], [1]),
        ([359], [1], [[6]], [1], [1]),
        ([0], [0], [[-100]], [10], [1]),
        ([0], [0], [[100]], [10], [1]),
        ([0], [180], [[8]], [180], [1]),
        ([123], [123], [[9]], [0], [1]),
        ([0, 100], [0, 100], [[1, 9], [9, 2]], [0, 0], [1, 1]),
        ([0, 0], [0], [[3], [4]], [10, 10], [2]),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 3)
        m = rng.randint(0, 3)
        item_angles = [rng.randint(0, 359) for _ in range(n)]
        slot_angles = [rng.randint(0, 359) for _ in range(m)]
        window = [rng.randint(0, 90) for _ in range(n)]
        quota = [rng.randint(0, 2) for _ in range(m)]
        cost = [[rng.randint(-10, 10) for _ in range(m)] for _ in range(n)]
        cases.append((item_angles, slot_angles, cost, window, quota))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 60
        item_angles = [(6 * i) % 360 for i in range(n)]
        slot_angles = list(item_angles)
        window = [180] * n
        quota = [1] * n
        cost = [[rng.randint(-50, 50) for _ in range(n)] for _ in range(n)]
        cases.append((item_angles, slot_angles, cost, window, quota))
    return cases
