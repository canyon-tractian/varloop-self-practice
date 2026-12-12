SPEC = '''
incremental_knapsack_item_scoring(sizes, costs, values, capacity)

You are given n items. Item i has integer size sizes[i], integer cost costs[i], and integer value values[i]. The target capacity is an integer capacity.

The adversary may reveal items in any order; because the computation is offline, the optimal decision is a subset of items. The adversarial order does not change the optimal value. Return the optimal value and the tie-free lexicographic reconstruction.

Rules:
- Choose a subset S of item indices.
- The chosen items must satisfy sum_{i in S} sizes[i] <= capacity.
- Among all feasible subsets, maximize sum_{i in S} values[i].
- Among subsets attaining the maximal value, minimize sum_{i in S} costs[i].
- Among subsets attaining both, choose the lexicographically smallest tuple of 0-based item indices.
- Return a tuple (value, cost, indices), where indices is a tuple of item indices in increasing order.
- The empty subset is always feasible and returns (0, 0, ()).

Input limits:
- 0 <= n <= 3000.
- 0 <= capacity <= 40.
- sizes[i] is a positive integer up to 1000.
- costs[i] and values[i] are integers from 0 to 1000.
- The solution must handle the largest sizes in about a second.

Worked example:
sizes = [2, 3, 4]
costs = [1, 2, 3]
values = [4, 5, 6]
capacity = 5

Feasible best subset is {0, 1}: size 2 + 3 = 5, value 4 + 5 = 9, cost 1 + 2 = 3.
Return (9, 3, (0, 1)).
'''

ENTRY = "incremental_knapsack_item_scoring"

def brute(sizes, costs, values, capacity):
    n = len(sizes)
    best = None
    for mask in range(1 << n):
        total_size = 0
        total_cost = 0
        total_value = 0
        indices = []
        for i in range(n):
            if (mask >> i) & 1:
                total_size += sizes[i]
                total_cost += costs[i]
                total_value += values[i]
                indices.append(i)
        if total_size <= capacity:
            key = (-total_value, total_cost, tuple(indices))
            if best is None or key < best[0]:
                best = (key, total_value, total_cost, tuple(indices))
    if best is None:
        return (0, 0, ())
    return (best[1], best[2], best[3])

def gen_small(rng):
    edge = [
        ([], [], [], 0),
        ([], [], [], 5),
        ([3], [2], [10], 3),
        ([4], [2], [10], 3),
        ([1, 1], [1, 1], [5, 5], 1),
        ([1, 1], [2, 1], [5, 5], 1),
        ([1, 1], [1, 1], [5, 5], 2),
        ([2, 2], [1, 1], [7, 7], 2),
        ([1, 2, 3], [1, 1, 1], [1, 2, 3], 3),
        ([5], [9], [100], 4),
        ([1, 1, 1], [1, 1, 1], [1, 2, 3], 2),
        ([1, 1], [3, 3], [8, 8], 1),
        ([2, 2, 2], [1, 2, 3], [10, 10, 10], 4),
        ([1, 1, 2], [1, 1, 1], [4, 4, 9], 3),
        ([1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1], 2),
    ]
    tuples = list(edge)
    while len(tuples) < 28:
        n = rng.randint(0, 7)
        capacity = rng.randint(0, 6)
        sizes = [rng.randint(1, 8) for _ in range(n)]
        costs = [rng.randint(0, 9) for _ in range(n)]
        values = [rng.randint(0, 20) for _ in range(n)]
        tuples.append((sizes, costs, values, capacity))
    return tuples

def gen_large(rng):
    out = []
    for _ in range(3):
        n = 3000
        capacity = 40
        sizes = [rng.randint(1, 40) for _ in range(n)]
        costs = [rng.randint(0, 100) for _ in range(n)]
        values = [rng.randint(0, 1000) for _ in range(n)]
        out.append((sizes, costs, values, capacity))
    return out
