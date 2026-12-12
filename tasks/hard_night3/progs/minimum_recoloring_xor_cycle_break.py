import random

SPEC = '''
minimum_recoloring_xor_cycle_break(n, initial_colors, cycles)

You are given n vertices numbered 0..n-1. Each vertex i has initial color initial_colors[i] in {0,1}. A directed cycle is represented by an inclusive interval [l, r] of vertices (0 <= l < r < n); the cycle goes from l to r along the path and back from r to l. The xor label of a cycle is the xor of the colors of vertices l, l+1, ..., r. A cycle is invalid when its label is 1.

You may recolor vertices. Recoloring vertex i costs 1 and flips its color. The cycles are guaranteed to form a laminar family: any two cycles are either disjoint or one contains the other.

Return the minimum total recoloring cost that makes every listed cycle invalid. If no recoloring can do it, return -1.

Input limits: 0 <= n <= 300; len(initial_colors) = n; 0 <= len(cycles) <= 150; each cycle has 0 <= l < r < n; the cycles are laminar. The largest instances must be solved in about one second.

Worked example: minimum_recoloring_xor_cycle_break(4, [1, 1, 0, 0], [(0, 3), (1, 2)]) returns 1. The inner cycle [1, 2] already has label 1, so it is invalid. The outer cycle [0, 3] has label 0. Recoloring vertex 0 makes the outer label 1 while leaving the inner label 1, so cost 1 is sufficient; cost 0 is not.
'''

ENTRY = "minimum_recoloring_xor_cycle_break"


def brute(n, initial_colors, cycles):
    best = None
    for mask in range(1 << n):
        ok = True
        for l, r in cycles:
            label = 0
            for i in range(l, r + 1):
                current = initial_colors[i] ^ ((mask >> i) & 1)
                label ^= current
            if label != 1:
                ok = False
                break
        if ok:
            cost = bin(mask).count("1")
            if best is None or cost < best:
                best = cost
    return -1 if best is None else best


def gen_small(rng):
    tuples = [
        (0, [], []),
        (1, [0], []),
        (2, [0, 0], [(0, 1)]),
        (2, [1, 0], [(0, 1)]),
        (3, [0, 0, 0], [(0, 2)]),
        (3, [1, 1, 1], [(0, 2)]),
        (4, [0, 0, 0, 0], [(0, 3), (1, 2)]),
        (4, [1, 1, 0, 0], [(0, 3), (1, 2)]),
        (4, [0, 0, 0, 0], [(0, 1), (2, 3)]),
        (4, [1, 1, 1, 1], [(0, 1), (2, 3)]),
        (5, [0, 0, 0, 0, 0], [(0, 4), (1, 3)]),
        (5, [1, 0, 0, 0, 0], [(0, 4), (1, 3)]),
        (6, [0, 0, 0, 0, 0, 0], [(0, 5), (1, 4), (2, 3)]),
        (6, [0, 0, 0, 0, 0, 0], [(0, 1), (2, 3), (4, 5)]),
        (6, [0, 0, 0, 0, 0, 0], [(0, 5), (1, 2), (3, 4)]),
    ]
    while len(tuples) < 30:
        n = rng.choice([0, 1, 2, 3, 4, 5, 6])
        c = [rng.randint(0, 1) for _ in range(n)]
        cycles = []
        r = rng.random()
        if n >= 2 and r < 0.4:
            m = n // 2
            cycles = [(i, n - 1 - i) for i in range(m)]
        elif n >= 2 and r < 0.75:
            cycles = [(2 * i, 2 * i + 1) for i in range(n // 2)]
        elif n >= 5 and r < 0.9:
            cycles = [(0, n - 1), (1, 2), (3, 4)]
        tuples.append((n, c, cycles))
    return tuples


def gen_large(rng):
    n = 240
    c = [rng.randint(0, 1) for _ in range(n)]
    nested = [(i, n - 1 - i) for i in range(n // 2)]
    disjoint = [(2 * i, 2 * i + 1) for i in range(n // 2)]
    laminar = [(0, n - 1), (10, 20), (30, 50), (100, 150), (200, 230)]
    return [(n, c, nested), (n, c, disjoint), (n, c, laminar)]
