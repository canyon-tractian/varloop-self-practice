SPEC = '''
Task: Count paths from the origin cell (0, 0) to the target cell (R - 1, C - 1) in an R by C grid.

Function signature:
    potential_function_grid_move_count(potential, budget)

Input:
- potential: a nonempty list of nonempty lists of integers. All rows have the same length C. Let R be len(potential).
- budget: an integer.
- From cell (r, c), directed moves are allowed only to (r, c + 1) if c + 1 < C, to (r + 1, c) if r + 1 < R, and to (r + 1, c + 1) if r + 1 < R and c + 1 < C.
- A move from cell u to cell v is valid only if potential[v] - potential[u] <= budget.
- A path is a sequence of cells starting at (0, 0), ending at (R - 1, C - 1), and using only valid moves.

Return value:
- The number of distinct valid paths from (0, 0) to (R - 1, C - 1), modulo 1,000,000,007.
- Return 0 if there is no valid path.

Constraints:
- 1 <= R, C <= 250.
- potential values are integers between -1,000,000,000 and 1,000,000,000.
- budget is an integer between -1,000,000,000 and 1,000,000,000.
- The solution must handle the largest sizes in about one second.

Worked example:
potential = [[0, 2], [3, 4]]
budget = 2
Returns 1. The only valid path is (0, 0) -> (0, 1) -> (1, 1).
'''

ENTRY = "potential_function_grid_move_count"

def brute(potential, budget):
    MOD = 1_000_000_007
    if not potential or not potential[0]:
        return 0
    R = len(potential)
    C = len(potential[0])

    def dfs(r, c):
        if r == R - 1 and c == C - 1:
            return 1
        total = 0
        if c + 1 < C and potential[r][c + 1] - potential[r][c] <= budget:
            total = (total + dfs(r, c + 1)) % MOD
        if r + 1 < R and potential[r + 1][c] - potential[r][c] <= budget:
            total = (total + dfs(r + 1, c)) % MOD
        if r + 1 < R and c + 1 < C and potential[r + 1][c + 1] - potential[r][c] <= budget:
            total = (total + dfs(r + 1, c + 1)) % MOD
        return total

    return dfs(0, 0)

def gen_small(rng):
    cases = [
        ([[0]], 0),
        ([[5]], -10),
        ([[0, 10]], 10),
        ([[0, 10]], 9),
        ([[0], [10]], 10),
        ([[0], [10]], 9),
        ([[0, 5], [5, 10]], 5),
        ([[0, 5], [5, 10]], 4),
        ([[0, 0], [0, 0]], 0),
        ([[7, 7], [7, 7]], 100),
        ([[100, -100], [-100, 100]], 0),
        ([[100, -100], [-100, 100]], 200),
        ([[0, 1, 2], [3, 4, 5], [6, 7, 8]], 1),
        ([[0, 1, 2], [3, 4, 5], [6, 7, 8]], 100),
        ([[0, 100, 0], [100, 0, 100], [0, 100, 0]], 0),
        ([[0, 100, 0], [100, 0, 100], [0, 100, 0]], 100),
    ]
    for _ in range(12):
        r = rng.randint(1, 3)
        c = rng.randint(1, 3)
        potential = [[rng.randint(-5, 5) for _ in range(c)] for _ in range(r)]
        budget = rng.randint(-3, 6)
        cases.append((potential, budget))
    return cases

def gen_large(rng):
    size = 250
    all_equal = [[0 for _ in range(size)] for _ in range(size)]
    periodic = [[(r + c) % 7 for c in range(size)] for r in range(size)]
    random_potential = [[rng.randint(-1000, 1000) for _ in range(size)] for _ in range(size)]
    return [
        (all_equal, 0),
        (periodic, 1_000_000_000),
        (random_potential, 2000),
    ]
