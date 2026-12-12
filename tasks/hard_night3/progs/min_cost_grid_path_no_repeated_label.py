SPEC = '''
min_cost_grid_path_no_repeated_label(grid, right_labels, down_labels)

Find the minimum-cost monotone path from the top-left cell to the bottom-right cell of a weighted grid.

Arguments:
- grid: an n by m list of nonnegative integers. grid[i][j] is the cost of visiting cell (i, j).
- right_labels: for each cell (i, j) with j < m - 1, the label of the right edge from (i, j) to (i, j + 1). Represent as a list of n lists, each of length m - 1; if m == 1, use [].
- down_labels: for each cell (i, j) with i < n - 1, the label of the down edge from (i, j) to (i + 1, j). Represent as a list of n - 1 lists, each of length m; if n == 1, use [].

Rules:
- A path starts at (0, 0), ends at (n - 1, m - 1), and moves only right or down.
- The cost of a path is the sum of grid[i][j] over the cells visited, including the start and end cells.
- No edge label may appear more than once on a path.
- Input guarantee: every label except possibly 0 is used at most once on the grid; label 0 may appear on many edges.
- Return the minimum path cost as an integer. If no valid path exists, return None.
- If n == 0 or m == 0, return None.

Input size limits:
- 1 <= n, m <= 200.
- grid values are nonnegative integers up to 1000.
- Labels are nonnegative integers.
- A correct solution must handle the largest allowed inputs in about one second.

Worked example:
grid = [[1, 2], [3, 4]]
right_labels = [[5], [0]]
down_labels = [[0, 6]]

The right-then-down path visits cells (0, 0), (0, 1), (1, 1), has cost 1 + 2 + 4 = 7, and uses labels 5 and 6.
The down-then-right path uses label 0 twice, so it is invalid.
Return 7.
'''

ENTRY = "min_cost_grid_path_no_repeated_label"

def brute(grid, right_labels, down_labels):
    if not grid:
        return None
    n = len(grid)
    m = len(grid[0]) if n else 0
    if m == 0:
        return None

    best = None
    used = set()

    def dfs(i, j, cost, used):
        nonlocal best
        cost += grid[i][j]
        if i == n - 1 and j == m - 1:
            if best is None or cost < best:
                best = cost
            return
        if j < m - 1:
            lab = right_labels[i][j]
            if lab not in used:
                used.add(lab)
                dfs(i, j + 1, cost, used)
                used.remove(lab)
        if i < n - 1:
            lab = down_labels[i][j]
            if lab not in used:
                used.add(lab)
                dfs(i + 1, j, cost, used)
                used.remove(lab)

    dfs(0, 0, 0, used)
    return best

def gen_small(rng):
    cases = []
    cases.append(([], [], []))
    cases.append(([[]], [], []))
    cases.append(([[7]], [], []))
    cases.append(([[1, 2, 3]], [[4, 5]], []))
    cases.append(([[1], [2], [3]], [], [[4], [5]]))
    cases.append(([[1, 2], [3, 4]], [[5], [0]], [[0, 6]]))
    cases.append(([[1, 1], [1, 1]], [[1], [2]], [[3, 4]]))
    cases.append(([[10 ** 9, 10 ** 9], [10 ** 9, 10 ** 9]], [[1], [2]], [[3, 4]]))
    cases.append(([[1, 2], [3, 4]], [[0], [0]], [[0, 0]]))
    cases.append(([[5, 6], [7, 8]], [[1], [2]], [[3, 4]]))
    cases.append(([[0, 0], [0, 0]], [[0], [0]], [[0, 0]]))
    cases.append(([[3, 1], [2, 4]], [[9], [8]], [[7, 6]]))

    for _ in range(22):
        n = rng.randint(1, 3)
        m = rng.randint(1, 3)
        grid = [[rng.randint(0, 20) for _ in range(m)] for _ in range(n)]
        total = n * (m - 1) + (n - 1) * m
        label_values = list(range(1, total + 1))
        if total > 0 and rng.random() < 0.75:
            label_values[rng.randrange(total)] = 0

        if m > 1:
            right_labels = []
            idx = 0
            for _ in range(n):
                right_labels.append(label_values[idx:idx + m - 1])
                idx += m - 1
        else:
            right_labels = []

        if n > 1:
            down_labels = []
            for _ in range(n - 1):
                down_labels.append(label_values[idx:idx + m])
                idx += m
        else:
            down_labels = []

        cases.append((grid, right_labels, down_labels))

    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200
        m = 200
        grid = [[rng.randint(0, 1000) for _ in range(m)] for _ in range(n)]
        total = n * (m - 1) + (n - 1) * m
        zero_count = total // 5
        zero_indices = set(rng.sample(range(total), zero_count))
        label_values = []
        next_label = 1
        for idx in range(total):
            if idx in zero_indices:
                label_values.append(0)
            else:
                label_values.append(next_label)
                next_label += 1

        right_labels = []
        idx = 0
        for _ in range(n):
            right_labels.append(label_values[idx:idx + m - 1])
            idx += m - 1

        down_labels = []
        for _ in range(n - 1):
            down_labels.append(label_values[idx:idx + m])
            idx += m

        cases.append((grid, right_labels, down_labels))
    return cases
