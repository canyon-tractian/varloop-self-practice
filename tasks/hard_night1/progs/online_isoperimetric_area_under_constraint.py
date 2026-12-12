import itertools

SPEC = '''
online_isoperimetric_area_under_constraint(rows, cols, blocked, start, goal) -> int

You are given a rows by cols grid of cells with 0-based coordinates (r, c), where 0 <= r < rows and 0 <= c < cols. Some cells are blocked. A particle starts at start and wants to reach goal. It may move only to an unblocked cell that is adjacent by a shared edge (up, down, left, or right).

blocked is a list of [r, c] cells that cannot be used. start and goal are [r, c] cells. Coordinates are lists, not tuples.

Return an integer:
- If start or goal is a blocked cell, return -1.
- If start equals goal, return 0.
- Otherwise, find the minimum number of unblocked cells, excluding start and goal, whose removal makes start and goal disconnected by any path of unblocked cells. Return that minimum number. If start and goal are already disconnected, return 0.

Input size limits: 1 <= rows, cols <= 40; blocked has at most 400 cells; start and goal are inside the grid; blocked contains no duplicates. The solution must handle the largest allowed sizes in about a second.

Worked example:
rows = 2, cols = 2, blocked = [], start = [0, 0], goal = [1, 1]
The two middle cells (0, 1) and (1, 0) are the only possible separator cells. Removing either one alone leaves a path through the other cell, so the minimum separator has size 2.
Return: 2
'''

ENTRY = "online_isoperimetric_area_under_constraint"

def brute(rows, cols, blocked, start, goal):
    blocked_set = set(tuple(cell) for cell in blocked)
    s = tuple(start)
    t = tuple(goal)

    if s in blocked_set or t in blocked_set:
        return -1
    if s == t:
        return 0

    candidates = [
        (r, c)
        for r in range(rows)
        for c in range(cols)
        if (r, c) not in blocked_set and (r, c) != s and (r, c) != t
    ]

    def connected_after_removal(removed):
        blocked_local = blocked_set | set(removed)
        seen = {s}
        stack = [s]
        while stack:
            u = stack.pop()
            if u == t:
                return True
            r, c = u
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                v = (r + dr, c + dc)
                if 0 <= v[0] < rows and 0 <= v[1] < cols:
                    if v not in blocked_local and v not in seen:
                        seen.add(v)
                        stack.append(v)
        return False

    for size in range(0, len(candidates) + 1):
        for combo in itertools.combinations(candidates, size):
            if not connected_after_removal(combo):
                return size
    return len(candidates)

def gen_small(rng):
    cases = [
        (1, 1, [], [0, 0], [0, 0]),
        (1, 2, [], [0, 0], [0, 1]),
        (2, 2, [], [0, 0], [1, 1]),
        (2, 2, [[0, 1], [1, 0]], [0, 0], [1, 1]),
        (2, 2, [[0, 1]], [0, 0], [1, 1]),
        (2, 2, [[0, 1], [1, 0]], [0, 0], [0, 1]),
        (2, 2, [[0, 0]], [0, 0], [1, 1]),
        (1, 3, [[0, 1]], [0, 0], [0, 2]),
        (1, 3, [], [0, 0], [0, 2]),
        (3, 3, [[1, 1]], [0, 0], [2, 2]),
        (3, 3, [[0, 1], [1, 0], [1, 2], [2, 1]], [0, 0], [2, 2]),
        (4, 4, [[1, 1], [1, 2], [2, 1], [2, 2]], [0, 0], [3, 3]),
    ]

    for _ in range(45):
        rows = rng.randint(1, 4)
        cols = rng.randint(1, 4)
        blocked = []
        for r in range(rows):
            for c in range(cols):
                if rng.random() < 0.22:
                    blocked.append([r, c])

        if rng.random() < 0.10:
            start = [rng.randrange(rows), rng.randrange(cols)]
            goal = list(start)
        else:
            start = [rng.randrange(rows), rng.randrange(cols)]
            goal = [rng.randrange(rows), rng.randrange(cols)]

        cases.append((rows, cols, blocked, start, goal))

    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        rows = 40
        cols = 40
        blocked = []
        for r in range(rows):
            for c in range(cols):
                if rng.random() < 0.08:
                    blocked.append([r, c])
        blocked = [cell for cell in blocked if cell != [0, 0] and cell != [rows - 1, cols - 1]]
        cases.append((rows, cols, blocked, [0, 0], [rows - 1, cols - 1]))
    return cases
