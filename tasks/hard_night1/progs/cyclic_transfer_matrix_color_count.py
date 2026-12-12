import itertools

SPEC = '''
cyclic_transfer_matrix_color_count(n, k, edge_weights, allowed_xor, target_color, max_target_count)

Count colorings c of the n vertices of a cycle (vertices 0..n-1; edge i connects i to (i+1)%n) with colors 0..k-1. k is a power of two. edge_weights has length n and entries 0 or 1. allowed_xor is a list of distinct integers in [0,k-1]. target_color is in [0,k-1], and max_target_count is an integer from 0 to n.

Rules:
- For every edge i, let x = c[i] ^ c[(i+1)%n]. If edge_weights[i] == 0, require x in allowed_xor. If edge_weights[i] == 1, require x in allowed_xor and x is odd (x & 1 == 1).
- The number of vertices i with c[i] == target_color must be at most max_target_count.
- Return the integer number of valid colorings.

Input size limits: 3 <= n <= 160, k in {2,4}, edge_weights length n, allowed_xor may be empty, target_color valid, and 0 <= max_target_count <= n. The largest allowed cases must be solvable in about a second.

Worked example: cyclic_transfer_matrix_color_count(4, 2, [0,0,0,0], [1], 0, 2) == 2. The valid colorings are [0,1,0,1] and [1,0,1,0].
'''

ENTRY = "cyclic_transfer_matrix_color_count"

def brute(n, k, edge_weights, allowed_xor, target_color, max_target_count):
    allowed = set(allowed_xor)
    total = 0
    for coloring in itertools.product(range(k), repeat=n):
        ok = True
        for i in range(n):
            j = (i + 1) % n
            x = coloring[i] ^ coloring[j]
            if x not in allowed:
                ok = False
                break
            if edge_weights[i] == 1 and ((x & 1) != 1):
                ok = False
                break
        if not ok:
            continue
        target_count = 0
        for col in coloring:
            if col == target_color:
                target_count += 1
        if target_count <= max_target_count:
            total += 1
    return total

def gen_small(rng):
    cases = [
        (3, 2, [0, 0, 0], [1], 0, 0),
        (4, 2, [0, 0, 0, 0], [1], 0, 2),
        (4, 2, [1, 1, 1, 1], [1], 0, 2),
        (4, 2, [1, 1, 1, 1], [0], 0, 4),
        (5, 2, [0, 0, 0, 0, 0], [1], 0, 2),
        (5, 2, [0, 0, 0, 0, 0], [0], 0, 4),
        (3, 4, [0, 0, 0], [0], 0, 3),
        (3, 4, [0, 0, 0], [1], 0, 0),
        (4, 4, [0, 1, 0, 1], [2], 1, 1),
        (3, 2, [1, 0, 1], [1], 1, 1),
        (4, 2, [0, 1, 0, 1], [1], 1, 0),
        (5, 4, [1, 1, 0, 1, 0], [3], 2, 2),
    ]
    while len(cases) < 25:
        n = rng.choice([3, 4, 5])
        k = rng.choice([2, 4])
        edge_weights = [rng.choice([0, 1]) for _ in range(n)]
        allowed_xor = rng.sample(list(range(k)), k=rng.choice([0, 1, 2]))
        target_color = rng.randrange(k)
        max_target_count = rng.randrange(n + 1)
        cases.append((n, k, edge_weights, allowed_xor, target_color, max_target_count))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 160
        k = 4
        edge_weights = [rng.choice([0, 1]) for _ in range(n)]
        allowed_xor = rng.sample([0, 1, 2, 3], k=rng.choice([1, 2, 3]))
        target_color = rng.randrange(k)
        max_target_count = n
        cases.append((n, k, edge_weights, allowed_xor, target_color, max_target_count))
    return cases
