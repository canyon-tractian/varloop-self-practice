import random
import itertools

SPEC = '''
strict_run_xor_relabel_cost(runs, palette_size)

You are given the colors of adjacent constant runs in order: runs is a list of integers,
each in [0, palette_size - 1]. For run i (0-based), the xor label after recoloring it to color x_i
is label_i = x_i XOR i. The labels must strictly increase: label_0 < label_1 < ... < label_{n-1}.

You may recolor each run to any color in [0, palette_size - 1]. The cost of recoloring run i from c_i to x_i is
popcount(x_i XOR c_i), i.e. the number of set bits in the xor of the two colors. The total cost is the sum
over all runs. Among all colorings satisfying the strict-increase rule, minimize total cost; among those,
maximize the number of runs whose color is unchanged.

Return a tuple (cost, unchanged).

Input limits: 0 <= len(runs) <= 800, 2 <= palette_size <= 8. The solution must handle the largest
inputs in about one second.

Worked example:
strict_run_xor_relabel_cost([1, 0, 1], 2) == (1, 2)
One optimal recoloring is x = [0, 0, 1], giving labels [0, 1, 3], cost 1, and 2 unchanged runs.
'''

ENTRY = "strict_run_xor_relabel_cost"


def brute(runs, palette_size):
    n = len(runs)
    best = None
    for combo in itertools.product(range(palette_size), repeat=n):
        labels = [x ^ i for i, x in enumerate(combo)]
        ok = True
        for i in range(n - 1):
            if labels[i] >= labels[i + 1]:
                ok = False
                break
        if not ok:
            continue
        cost = 0
        unchanged = 0
        for x, c in zip(combo, runs):
            v = x ^ c
            cost += bin(v).count("1")
            if x == c:
                unchanged += 1
        key = (cost, -unchanged)
        if best is None or key < best[0]:
            best = (key, cost, unchanged)
    if best is None:
        return (None, None)
    return (best[1], best[2])


def gen_small(rng):
    tuples = [
        ([], 2),
        ([0], 2),
        ([1], 2),
        ([0, 1], 2),
        ([1, 0], 2),
        ([0, 0, 0], 2),
        ([1, 1, 1], 2),
        ([0, 1, 0, 1], 2),
        ([1, 0, 1, 0], 2),
        ([0, 1, 1, 0], 3),
        ([2, 1, 0, 2], 3),
        ([0, 2, 1, 2], 3),
        ([1, 1, 0, 2], 3),
        ([2, 2, 2, 2], 3),
        ([0, 0, 1, 1], 2),
        ([1, 1, 0, 0], 2),
        ([0, 1, 0, 0], 2),
        ([1, 0, 1, 1], 2),
        ([2, 0, 2, 1], 3),
        ([1, 2, 1, 0], 3),
        ([0, 2, 2, 1], 3),
        ([2, 1, 2, 0], 3),
        ([1, 0, 2, 1], 3),
        ([0, 1, 2, 0], 3),
        ([2, 0, 1, 2], 3),
    ]
    return tuples


def gen_large(rng):
    tuples = []
    n = 800
    m = 8
    tuples.append(([0] * n, m))
    tuples.append(([i % 2 for i in range(n)], m))
    tuples.append(([rng.randrange(m) for _ in range(n)], m))
    return tuples
