import itertools

SPEC = '''
nested_window_capacity_penalty_flow(windows, demands, capacities, open_costs, skip_penalties)

You are given n nested integer intervals. For every pair i, j, one interval contains the other. Window i has capacity capacities[i], demand demands[i], open cost open_costs[i], and skip penalty skip_penalties[i].

If window i is open, exactly demands[i] units of flow must pass through it; otherwise 0 units pass through it. An open window i may carry at most capacities[i] units. Nested precedence: if window i is open and window j contains window i, then window j must be open. Nested flow conservation: if window i contains window j and window j is open, then demands[i] >= demands[j]. A window with demands[i] > 0 must be open. The cost of an open window is open_costs[i]; the cost of a closed window is skip_penalties[i]. Return the minimum total cost, or -1 if no assignment is feasible.

Input limits: 0 <= n <= 2000; integer values are nonnegative and at most 10^9; all windows are nested. A solution must handle the largest cases in about one second.

Worked example: windows=[[0,10],[2,8],[4,6]], demands=[2,1,0], capacities=[3,2,1], open_costs=[10,20,30], skip_penalties=[5,15,25]. Windows 0 and 1 are forced open by demands. Window 2 is optional; closing it costs 25 and opening it costs 30, so close it. Total cost = 10 + 20 + 25 = 55. Return 55.
'''

ENTRY = "nested_window_capacity_penalty_flow"


def brute(windows, demands, capacities, open_costs, skip_penalties):
    n = len(windows)

    def contains(i, j):
        return windows[i][0] <= windows[j][0] and windows[i][1] >= windows[j][1]

    optional = [i for i in range(n) if demands[i] == 0]
    forced = [i for i in range(n) if demands[i] > 0]
    best = None

    for size in range(len(optional) + 1):
        for subset in itertools.combinations(optional, size):
            open_set = set(forced) | set(subset)
            ok = True

            for i in open_set:
                if demands[i] > capacities[i]:
                    ok = False
                    break
                for j in range(n):
                    if j == i:
                        continue
                    if contains(j, i) and j not in open_set:
                        ok = False
                        break
                if not ok:
                    break
            if not ok:
                continue

            for i in range(n):
                for j in range(n):
                    if i == j:
                        continue
                    if contains(i, j) and j in open_set and demands[i] < demands[j]:
                        ok = False
                        break
                if not ok:
                    break
            if not ok:
                continue

            cost = sum(open_costs[i] for i in open_set) + sum(
                skip_penalties[i] for i in range(n) if i not in open_set
            )
            if best is None or cost < best:
                best = cost

    return -1 if best is None else best


def gen_small(rng):
    cases = [
        ([], [], [], [], []),
        ([[0, 1]], [0], [0], [5], [7]),
        ([[0, 1]], [1], [1], [10], [100]),
        ([[0, 1]], [1], [0], [10], [100]),
        ([[0, 10], [2, 8]], [1, 0], [1, 0], [5, 10], [100, 1]),
        ([[0, 10], [2, 8]], [0, 1], [1, 1], [5, 10], [100, 100]),
        ([[0, 10], [2, 8]], [2, 1], [2, 1], [10, 20], [100, 100]),
        ([[0, 10], [2, 8]], [0, 0], [0, 0], [5, 10], [7, 3]),
        ([[0, 1]], [0], [0], [5], [5]),
        ([[0, 1]], [0], [0], [0], [0]),
        ([[0, 10], [2, 8], [4, 6]], [1, 1, 0], [1, 1, 0], [1, 2, 3], [100, 100, 100]),
        ([[0, 10], [2, 8], [4, 6]], [0, 0, 0], [0, 0, 0], [1, 2, 3], [4, 5, 6]),
        ([[0, 1]], [0], [0], [10 ** 9], [10 ** 9]),
        ([[0, 1]], [0], [0], [10 ** 9], [0]),
        ([[0, 10], [2, 8]], [0, 0], [0, 0], [10 ** 9, 10 ** 9], [0, 10 ** 9]),
        ([[0, 10], [2, 8]], [0, 0], [0, 0], [3, 4], [2, 5]),
        ([[0, 10], [2, 8]], [1, 0], [1, 0], [100, 1], [0, 100]),
        ([[0, 10], [2, 8], [4, 6]], [2, 2, 2], [2, 2, 2], [1, 2, 3], [100, 100, 100]),
    ]

    while len(cases) < 25:
        n = rng.randint(0, 4)
        windows = []
        left, right = 0, 10
        for _ in range(n):
            windows.append([left, right])
            left += rng.randint(1, 2)
            right -= rng.randint(1, 2)
        demands = [rng.randint(0, 2) for _ in range(n)]
        capacities = [rng.randint(0, 3) for _ in range(n)]
        open_costs = [rng.randint(0, 20) for _ in range(n)]
        skip_penalties = [rng.randint(0, 20) for _ in range(n)]
        cases.append((windows, demands, capacities, open_costs, skip_penalties))

    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 2000
        windows = [[i, 2 * n - i] for i in range(n)]
        demands = [max(0, 500 - i) for i in range(n)]
        capacities = [max(demands[i], 1000 - i) for i in range(n)]
        open_costs = [rng.randint(0, 10 ** 9) for _ in range(n)]
        skip_penalties = [rng.randint(0, 10 ** 9) for _ in range(n)]
        cases.append((windows, demands, capacities, open_costs, skip_penalties))
    return cases
