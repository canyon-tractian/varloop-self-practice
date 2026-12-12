SPEC = '''
lattice_path_forbidden_cell_xor_budget(n, m, forbidden, budget)

Count monotone grid paths from cell (0, 0) to cell (n, m). A path uses only right moves (x + 1, y) and down moves (x, y + 1). The path visits every cell it passes through, including (0, 0) and (n, m).

For a cell (x, y), define cell_xor(x, y) = x ^ y. For a path, define path_xor as the bitwise XOR of cell_xor over all visited cells. Define path_parity = path_xor & 1.

The path must avoid the forbidden cell: it may not visit forbidden. If forbidden is (0, 0) or (n, m), the answer is 0.

Return the number of valid paths whose path_parity equals budget. budget is either 0 or 1.

Input limits: n and m are nonnegative integers with 0 <= n, m <= 1000. forbidden is a tuple (fr, fc) with 0 <= fr <= n and 0 <= fc <= m. budget is 0 or 1. The returned count can be very large; return a Python integer. The solution must handle the largest inputs in about one second.

Worked example:
lattice_path_forbidden_cell_xor_budget(2, 1, (1, 0), 0) == 1

Only the path D, R, R avoids (1, 0). Its visited cells are (0, 0), (0, 1), (1, 1), (2, 1). Their cell_xor values are 0, 1, 0, 3, whose XOR is 2, whose parity is 0, matching budget 0.
'''

ENTRY = "lattice_path_forbidden_cell_xor_budget"

def brute(n, m, forbidden, budget):
    if budget not in (0, 1):
        return 0
    if forbidden == (0, 0) or forbidden == (n, m):
        return 0

    count = 0

    def rec(x, y, parity):
        nonlocal count
        if (x, y) == (n, m):
            if parity == budget:
                count += 1
            return
        for dx, dy in ((1, 0), (0, 1)):
            nx, ny = x + dx, y + dy
            if nx > n or ny > m:
                continue
            if (nx, ny) == forbidden:
                continue
            rec(nx, ny, parity ^ (((nx ^ ny) & 1)))

    rec(0, 0, 0)
    return count

def gen_small(rng):
    cases = [
        (0, 0, (0, 0), 0),
        (0, 0, (0, 0), 1),
        (0, 1, (0, 0), 0),
        (0, 1, (0, 1), 0),
        (0, 2, (0, 1), 0),
        (1, 0, (0, 0), 0),
        (1, 0, (1, 0), 1),
        (2, 0, (1, 0), 0),
        (1, 1, (0, 0), 0),
        (1, 1, (1, 1), 0),
        (1, 1, (1, 0), 0),
        (1, 1, (1, 0), 1),
        (1, 1, (0, 1), 0),
        (1, 1, (0, 1), 1),
        (2, 1, (1, 0), 0),
        (2, 1, (1, 0), 1),
        (2, 1, (0, 1), 0),
        (2, 1, (2, 1), 0),
        (2, 2, (1, 1), 0),
        (2, 2, (1, 1), 1),
        (3, 1, (1, 0), 0),
        (3, 1, (2, 0), 1),
        (2, 2, (0, 0), 1),
        (2, 2, (2, 2), 0),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 4)
        m = rng.randint(0, 4)
        fr = rng.randint(0, n)
        fc = rng.randint(0, m)
        budget = rng.randint(0, 1)
        cases.append((n, m, (fr, fc), budget))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = rng.randint(700, 1000)
        m = rng.randint(700, 1000)
        fr = rng.randint(1, n - 1)
        fc = rng.randint(0, m)
        budget = rng.randint(0, 1)
        cases.append((n, m, (fr, fc), budget))
    return cases
