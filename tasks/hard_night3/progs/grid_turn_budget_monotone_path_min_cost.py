import random

SPEC = '''
grid_turn_budget_monotone_path_min_cost(costs, forbidden_row_parity, forbidden_col_parity, turn_budget)

You are given an R by C integer grid `costs`, 0-indexed. Start at cell (0, 0) and end at cell (R - 1, C - 1). A path consists only of moves one cell to the right (same row, column + 1) or one cell down (row + 1, same column).

A cell (r, c) is forbidden when r % 2 == forbidden_row_parity and c % 2 == forbidden_col_parity. A valid path may not visit any forbidden cell.

The cost of a path is the sum of `costs[r][c]` over all cells visited, including the start and end cells. A turn is a change from a right move to a down move or vice versa. `turn_budget` is the maximum allowed number of turns in a path.

Return the minimum possible path cost, or None if no valid path exists.

Input limits: 1 <= R, C <= 160, 0 <= turn_budget <= 3, forbidden_row_parity and forbidden_col_parity are 0 or 1, and costs are integers from 0 to 1000. The solution must handle the largest sizes in about a second.

Worked example:
costs = [[1, 2], [3, 4]]
forbidden_row_parity = 0
forbidden_col_parity = 1
turn_budget = 1

Cell (0, 1) is forbidden. The only valid one-turn path goes down then right, visiting (0, 0), (1, 0), (1, 1), with cost 1 + 3 + 4 = 8. Return 8.
'''

ENTRY = "grid_turn_budget_monotone_path_min_cost"


def brute(costs, forbidden_row_parity, forbidden_col_parity, turn_budget):
    R = len(costs)
    C = len(costs[0]) if R else 0
    if R == 0 or C == 0:
        return None

    def allowed(r, c):
        return not (r % 2 == forbidden_row_parity and c % 2 == forbidden_col_parity)

    best = None

    def rec(r, c, last_move, turns, cost):
        nonlocal best
        if r == R - 1 and c == C - 1:
            if turns <= turn_budget:
                if best is None or cost < best:
                    best = cost
            return
        for dr, dc, move in ((0, 1, "R"), (1, 0, "D")):
            nr, nc = r + dr, c + dc
            if nr >= R or nc >= C:
                continue
            if not allowed(nr, nc):
                continue
            new_turns = turns if last_move is None or move == last_move else turns + 1
            if new_turns > turn_budget:
                continue
            rec(nr, nc, move, new_turns, cost + costs[nr][nc])

    if not allowed(0, 0):
        return None
    rec(0, 0, None, 0, costs[0][0])
    return best


def gen_small(rng):
    cases = [
        ([[5]], 1, 1, 0),
        ([[5]], 0, 0, 0),
        ([[1, 2, 3]], 1, 1, 0),
        ([[1], [2], [3]], 1, 1, 0),
        ([[1, 2], [3, 4]], 0, 1, 1),
        ([[1, 2], [3, 4]], 0, 1, 0),
        ([[1, 1], [1, 1]], 1, 1, 1),
        ([[0, 5, 0], [5, 0, 5], [0, 5, 0]], 1, 1, 2),
        ([[2, 0, 2], [0, 1, 0], [2, 0, 2]], 0, 1, 1),
        ([[1, 2, 3, 4], [5, 6, 7, 8]], 1, 0, 2),
        ([[1, 2], [3, 4], [5, 6]], 0, 0, 2),
        ([[1, 2], [3, 4], [5, 6]], 1, 1, 2),
        ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 0, 1, 3),
        ([[9, 9, 9], [9, 9, 9]], 0, 1, 2),
        ([[1, 2, 3, 4, 5]], 0, 1, 0),
        ([[1, 2, 3, 4, 5]], 1, 1, 0),
        ([[1], [2], [3], [4]], 0, 1, 0),
        ([[1, 2], [3, 4]], 1, 0, 1),
    ]
    while len(cases) < 30:
        R = rng.randint(1, 3)
        C = rng.randint(1, 3)
        costs = [[rng.randint(0, 9) for _ in range(C)] for _ in range(R)]
        cases.append((costs, rng.randint(0, 1), rng.randint(0, 1), rng.randint(0, 2)))
    return cases


def gen_large(rng):
    R = C = 160
    costs1 = [[rng.randint(0, 100) for _ in range(C)] for _ in range(R)]
    costs2 = [[rng.randint(0, 100) for _ in range(C)] for _ in range(R)]
    costs3 = [[rng.randint(0, 100) for _ in range(C)] for _ in range(R)]
    return [
        (costs1, 0, 1, 1),
        (costs2, 1, 0, 2),
        (costs3, 0, 1, 3),
    ]
