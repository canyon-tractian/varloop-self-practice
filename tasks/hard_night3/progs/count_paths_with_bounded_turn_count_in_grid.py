SPEC = '''
count_paths_with_bounded_turn_count_in_grid(rows, cols, start, end, turn_budget)

Count monotone paths from start to end on a rows by cols grid.

Rules:
- Coordinates are 0-based. start=(sr, sc), end=(er, ec).
- 0 <= sr <= er < rows and 0 <= sc <= ec < cols.
- Moves are only right (dr=0, dc=1) and down (dr=1, dc=0).
- A path is a sequence of right/down moves from start to end.
- A turn is a change of direction between consecutive moves. The initial move creates no turn.
- Encode moves as bits: right=0, down=1. Read the move bits left-to-right as a binary number.
- A path is Monday-compatible iff that binary number is divisible by 7.
- Return the number of Monday-compatible monotone paths whose turn count is at most turn_budget.

Input size limits:
- rows and cols are integers from 1 to 220.
- turn_budget is an integer from 0 to 4.
- start and end are valid 0-based coordinates with start <= end componentwise.
- The solution must handle the largest sizes in about a second.

Worked example:
count_paths_with_bounded_turn_count_in_grid(4, 2, (0, 0), (3, 1), 1)
returns 2.
The path needs three down moves and one right move. The compatible sequences are RDDD (bits 0111 = 7) and DDDR (bits 1110 = 14), each with exactly one turn.
'''

ENTRY = "count_paths_with_bounded_turn_count_in_grid"

def brute(rows, cols, start, end, turn_budget):
    sr, sc = start
    er, ec = end
    if sr > er or sc > ec or sr < 0 or sc < 0 or er >= rows or ec >= cols:
        return 0

    count = 0

    def rec(r, c, last, turns, value):
        nonlocal count
        if r == er and c == ec:
            if turns <= turn_budget and value % 7 == 0:
                count += 1
            return
        for dr, dc, bit, name in ((0, 1, 0, "R"), (1, 0, 1, "D")):
            nr, nc = r + dr, c + dc
            if nr > er or nc > ec:
                continue
            new_turns = turns + (1 if last is not None and name != last else 0)
            if new_turns > turn_budget:
                continue
            rec(nr, nc, name, new_turns, value * 2 + bit)

    rec(sr, sc, None, 0, 0)
    return count

def gen_small(rng):
    cases = [
        (1, 1, (0, 0), (0, 0), 0),
        (1, 1, (0, 0), (0, 0), 5),
        (1, 4, (0, 0), (0, 3), 0),
        (4, 1, (0, 0), (3, 0), 0),
        (2, 2, (0, 0), (1, 1), 0),
        (2, 2, (0, 0), (1, 1), 1),
        (2, 2, (0, 0), (1, 1), 2),
        (3, 3, (0, 0), (2, 2), 0),
        (3, 3, (0, 0), (2, 2), 1),
        (3, 3, (0, 0), (2, 2), 2),
        (4, 2, (0, 0), (3, 1), 1),
        (4, 2, (0, 0), (3, 1), 0),
        (4, 2, (0, 0), (3, 1), 2),
        (2, 5, (0, 0), (1, 4), 1),
        (5, 2, (0, 0), (4, 1), 1),
        (2, 3, (0, 0), (1, 2), 1),
        (3, 2, (0, 0), (2, 1), 1),
        (1, 7, (0, 0), (0, 6), 0),
        (7, 1, (0, 0), (6, 0), 0),
        (2, 2, (0, 0), (1, 1), 3),
    ]
    while len(cases) < 30:
        rows = rng.randint(1, 4)
        cols = rng.randint(1, 4)
        sr = rng.randint(0, rows - 1)
        sc = rng.randint(0, cols - 1)
        er = rng.randint(sr, rows - 1)
        ec = rng.randint(sc, cols - 1)
        budget = rng.randint(0, 3)
        cases.append((rows, cols, (sr, sc), (er, ec), budget))
    return cases

def gen_large(rng):
    return [
        (220, 220, (0, 0), (219, 219), 4),
        (220, 220, (20, 30), (219, 219), 3),
        (220, 220, (0, 0), (219, 219), 0),
    ]
