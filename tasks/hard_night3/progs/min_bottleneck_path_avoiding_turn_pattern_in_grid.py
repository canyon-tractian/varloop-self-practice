import random

SPEC = '''
min_bottleneck_path_avoiding_turn_pattern_in_grid(rows, cols, cost, forbidden)

Find a monotone grid path from source cell (0, 0) to sink cell (rows - 1, cols - 1).
Moves are only right ('R') or down ('D'). The cost of moving into cell (r, c) is cost[r][c];
the source cell cost is not counted. The bottleneck cost of a path is the maximum cost of
the cells entered after the source.

Adjacent moves form adjacent-turn patterns: two consecutive moves, such as 'RR', 'RD', 'DR', or 'DD'.
The list `forbidden` contains such two-character strings. A path is valid only if no adjacent
pair of moves in the path appears in `forbidden`.

Return the minimum possible bottleneck cost over all valid paths. Return None if no valid path exists.
If rows == 0 or cols == 0, return None. If rows == 1 and cols == 1, return 0.

Input limits: 1 <= rows, cols <= 80; cost is a rows by cols list of integers from 0 to 10**9;
forbidden is a list of unique strings from {'RR', 'RD', 'DR', 'DD'}. The solution must handle the
largest sizes in about a second.

Worked example:
rows = 2, cols = 3
cost = [[0, 5, 1], [10, 2, 9]]
forbidden = ['RD']
Valid paths: only D,R,R, entering costs 10, 2, 9, so the bottleneck cost is 10.
Return value: 10
'''

ENTRY = "min_bottleneck_path_avoiding_turn_pattern_in_grid"


def brute(rows, cols, cost, forbidden):
    if rows <= 0 or cols <= 0:
        return None
    if rows == 1 and cols == 1:
        return 0

    forbidden_set = set(forbidden)
    best = None
    entered_costs = []

    def rec(r, c, prev_move):
        nonlocal best
        if r == rows - 1 and c == cols - 1:
            value = max(entered_costs) if entered_costs else 0
            if best is None or value < best:
                best = value
            return

        for dr, dc, move in ((0, 1, 'R'), (1, 0, 'D')):
            nr, nc = r + dr, c + dc
            if nr >= rows or nc >= cols:
                continue
            if prev_move is not None and (prev_move + move) in forbidden_set:
                continue
            entered_costs.append(cost[nr][nc])
            rec(nr, nc, move)
            entered_costs.pop()

    rec(0, 0, None)
    return best


def gen_small(rng):
    cases = [
        (0, 3, [], []),
        (2, 0, [], []),
        (1, 1, [[7]], []),
        (1, 4, [[3, 1, 4, 1]], []),
        (4, 1, [[5], [2], [8], [1]], []),
        (2, 2, [[0, 1], [2, 3]], ['RD']),
        (2, 2, [[4, 4], [4, 4]], ['RR', 'DD']),
        (2, 3, [[0, 5, 1], [10, 2, 9]], ['RD']),
        (3, 2, [[1, 2], [3, 4], [5, 6]], ['RR', 'DD', 'RD', 'DR']),
        (3, 3, [[0, 0, 0], [0, 0, 0], [0, 0, 0]], []),
        (2, 4, [[9, 8, 7, 6], [5, 4, 3, 2]], ['DD']),
        (4, 2, [[1, 9], [2, 8], [3, 7], [4, 6]], ['RR']),
    ]

    for _ in range(32):
        rows = rng.randint(1, 4)
        cols = rng.randint(1, 4)
        cost = [[rng.randint(0, 9) for _ in range(cols)] for _ in range(rows)]
        forbidden = [
            p for p in ('RR', 'RD', 'DR', 'DD')
            if rng.random() < 0.25
        ]
        cases.append((rows, cols, cost, forbidden))

    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        rows = 80
        cols = 80
        cost = [
            [rng.randint(0, 10 ** 9) for _ in range(cols)]
            for _ in range(rows)
        ]
        forbidden = [
            p for p in ('RR', 'RD', 'DR', 'DD')
            if rng.random() < 0.3
        ]
        cases.append((rows, cols, cost, forbidden))
    return cases
