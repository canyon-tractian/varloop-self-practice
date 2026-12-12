SPEC = '''time_expanded_cfg_min_cost_path_limited_switches(daily_cost, switch_cost, max_switches, start_mode, end_mode)

You are choosing a mode for each day of a weekly schedule. Days are 0-based. Day 0 must use start_mode and day n-1 must use end_mode.

Rules:
- daily_cost[i][j] is the cost of using mode j on day i.
- switch_cost[j][k] is the cost of switching from mode j on day i-1 to mode k on day i.
- A switch occurs on day i > 0 when mode[i] != mode[i-1].
- The number of switches over days 1..n-1 must be at most max_switches.
- Return the minimum total cost: sum of daily_cost[i][mode[i]] plus sum of switch_cost[mode[i-1]][mode[i]] over switching days.
- If no mode sequence satisfies the constraints, return None.

Input limits:
- 1 <= n <= 120, 1 <= m <= 8, 0 <= max_switches <= 3.
- daily_cost and switch_cost contain integers from 0 to 100.
- start_mode and end_mode are valid 0-based mode indices.
- The solution must handle the largest sizes in about a second.

Worked example:
daily_cost = [[10, 20], [30, 5], [1, 40]]
switch_cost = [[0, 100], [100, 0]]
max_switches = 1
start_mode = 0
end_mode = 1
Return 155.
'''

ENTRY = "time_expanded_cfg_min_cost_path_limited_switches"

def brute(daily_cost, switch_cost, max_switches, start_mode, end_mode):
    n = len(daily_cost)
    if n == 0:
        return 0
    m = len(daily_cost[0])
    if m == 0:
        return None

    seq = [0] * n
    best = None

    def rec(i, switches, total):
        nonlocal best
        if i == n:
            if switches <= max_switches:
                if best is None or total < best:
                    best = total
            return
        for mode in range(m):
            if i == 0 and mode != start_mode:
                continue
            if i == n - 1 and mode != end_mode:
                continue
            add = daily_cost[i][mode]
            sw = 0
            if i > 0:
                prev = seq[i - 1]
                if mode != prev:
                    sw = 1
                    add += switch_cost[prev][mode]
            if switches + sw > max_switches:
                continue
            seq[i] = mode
            rec(i + 1, switches + sw, total + add)
            seq[i] = 0

    rec(0, 0, 0)
    return best

def gen_small(rng):
    cases = [
        ([[5]], [[0]], 0, 0, 0),
        ([[7, 9]], [[0, 3], [4, 0]], 0, 0, 1),
        ([[7, 9]], [[0, 3], [4, 0]], 0, 1, 1),
        ([[1, 2], [3, 4]], [[0, 10], [10, 0]], 0, 0, 0),
        ([[1, 2], [3, 4]], [[0, 10], [10, 0]], 1, 0, 1),
        ([[1, 2], [3, 4]], [[0, 10], [10, 0]], 0, 0, 1),
        ([[10, 20], [30, 5], [1, 40]], [[0, 100], [100, 0]], 1, 0, 1),
        ([[0, 100], [100, 0], [0, 100]], [[0, 1], [1, 0]], 2, 0, 0),
        ([[5, 5], [5, 5]], [[0, 0], [0, 0]], 1, 0, 0),
        ([[100, 100], [100, 100], [100, 100]], [[0, 0], [0, 0]], 0, 1, 1),
        ([[2, 8], [9, 1], [4, 6]], [[0, 7], [3, 0]], 1, 0, 1),
        ([[2, 8], [9, 1], [4, 6]], [[0, 7], [3, 0]], 0, 0, 1),
        ([[3], [4]], [[0]], 5, 0, 0),
    ]
    for _ in range(15):
        n = rng.randint(1, 4)
        m = rng.randint(1, 3)
        k = rng.randint(0, 2)
        start = rng.randrange(m)
        end = rng.randrange(m)
        daily = [[rng.randint(0, 20) for _ in range(m)] for _ in range(n)]
        switch = [[rng.randint(0, 20) for _ in range(m)] for _ in range(m)]
        cases.append((daily, switch, k, start, end))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 120
        m = 8
        k = 3
        daily = [[rng.randint(0, 100) for _ in range(m)] for _ in range(n)]
        switch = [[rng.randint(0, 100) for _ in range(m)] for _ in range(m)]
        cases.append((daily, switch, k, 0, 0))
    return cases
