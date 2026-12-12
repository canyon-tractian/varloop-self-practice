SPEC = '''
stride_graph_shortest_path_with_modular_state

Signature:
    stride_graph_shortest_path_with_modular_state(n, d, strides, forbidden)

Return value:
    An integer: the minimum number of moves from residue 1 to residue n, or -1 if residue n is unreachable.

Rules:
    - Residues are integers 1 through n.
    - The state is an integer in 0 through d-1.
    - The start state is 0 at residue 1.
    - A move chooses a stride s from strides and moves from residue r with state q to:
        r' = ((r - 1 + s) mod n) + 1
        q' = (q + s) mod d
    - A residue r is forbidden if r mod d is in forbidden. Forbidden residues cannot be entered.
    - If residue 1 is forbidden, there is no valid path.
    - The goal is residue n, with any state, provided residue n is not forbidden.
    - strides may contain duplicates. forbidden is a list of distinct residues modulo d.
    - Return -1 when no path exists.

Input size limits:
    - 1 <= n <= 2000
    - 1 <= d <= 50
    - 1 <= len(strides) <= 12
    - 1 <= s <= 1000 for every s in strides
    - forbidden is a subset of {0, 1, ..., d-1}
    - A correct solution must handle the largest allowed inputs in about one second.

Worked example:
    stride_graph_shortest_path_with_modular_state(5, 2, [2], []) == 2
    Path: residue 1 state 0 -> residue 3 state 0 -> residue 5 state 0.
'''

ENTRY = "stride_graph_shortest_path_with_modular_state"

def brute(n, d, strides, forbidden):
    forb = set(forbidden)

    def bad(r):
        return (r % d) in forb

    start = (1, 0)
    if bad(1):
        return -1

    best = None
    visited = {start}

    def dfs(node, depth):
        nonlocal best
        r, state = node
        if r == n:
            if best is None or depth < best:
                best = depth
            return
        for s in strides:
            r2 = ((r - 1 + s) % n) + 1
            if bad(r2):
                continue
            state2 = (state + s) % d
            node2 = (r2, state2)
            if node2 in visited:
                continue
            visited.add(node2)
            dfs(node2, depth + 1)
            visited.remove(node2)

    dfs(start, 0)
    return -1 if best is None else best

def gen_small(rng):
    fixed = [
        (1, 1, [1], []),
        (1, 2, [5], [0]),
        (2, 1, [], []),
        (2, 2, [1], []),
        (3, 2, [1], []),
        (3, 2, [2], []),
        (3, 3, [1], [1]),
        (4, 2, [1], [1]),
        (4, 2, [1], [0]),
        (4, 2, [2], []),
        (5, 2, [2], []),
        (5, 2, [1, 4], [1]),
        (5, 2, [3], [0]),
        (5, 2, [2, 4], [0]),
        (4, 2, [2], [1]),
        (3, 2, [3], []),
        (4, 2, [1, 3], [0]),
        (5, 2, [1, 2], [1]),
        (4, 2, [3], [0]),
        (5, 2, [2], [1]),
        (3, 3, [2], [1]),
        (4, 3, [1], [0]),
        (5, 3, [1], [2]),
        (2, 3, [2], [2]),
        (5, 2, [1], [0]),
        (4, 2, [1, 2], [1]),
    ]
    tuples = list(fixed)
    while len(tuples) < 30:
        n = rng.randint(1, 4)
        d = rng.randint(1, 2)
        strides = [rng.randint(1, 2) for _ in range(rng.randint(0, 2))]
        forbidden = [x for x in range(d) if rng.random() < 0.25]
        tuples.append((n, d, strides, forbidden))
    return tuples

def gen_large(rng):
    return [
        (2000, 50, [7, 13, 29, 31, 37, 41, 43, 47], [3, 7, 11, 13, 17, 19, 23, 29, 31, 37]),
        (2000, 50, [1, 2, 3, 4, 5, 6, 7, 8], [0, 5, 10, 15, 20, 25, 30, 35, 40, 45]),
        (1500, 40, [11, 17, 23, 29, 31, 37, 41, 43], [1, 4, 9, 16, 25, 36, 7, 13, 21, 33]),
    ]
