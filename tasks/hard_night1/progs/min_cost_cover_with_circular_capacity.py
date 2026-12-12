import random

SPEC = '''
min_cost_cover_with_circular_capacity(n, length, arcs, capacities)

You are given a ring of n integer positions 0, 1, ..., n-1. An arc i is described by
[start_i, weight_i] and covers the cyclic interval
start_i, start_i + 1, ..., start_i + length - 1 (mod n), inclusive.
Each position j has a capacity capacities[j], which is either 0 or 1: at most that many
selected arcs may cover position j.

Choose any subset S of arcs. A position j is covered if at least one selected arc covers it.
The load of position j is the number of selected arcs covering j. The selection is valid
exactly when load(j) <= capacities[j] for every j.

Return a tuple (uncovered_count, minimum_weight):
- uncovered_count is the number of positions not covered by S.
- minimum_weight is the sum of weights of the selected arcs.
Among all valid selections, first minimize uncovered_count; among those, minimize minimum_weight.
The empty selection is always valid and returns (n, 0).

Input limits: 1 <= n <= 2500, 1 <= length <= n, 0 <= len(arcs) <= 2500,
0 <= start_i < n, 0 <= weight_i <= 10^9, capacities[j] in {0, 1}.
The solution must handle the largest sizes in about one second.

Worked example:
min_cost_cover_with_circular_capacity(
    5, 2,
    [[0, 4], [2, 1], [4, 1]],
    [1, 1, 1, 1, 1]
)
returns (1, 2).
The arcs cover {0, 1}, {2, 3}, and {4, 0}. Selecting the second and third arcs covers
{0, 2, 3, 4} with total weight 2 and leaves position 1 uncovered; no valid selection covers
all five positions.
'''

ENTRY = "min_cost_cover_with_circular_capacity"

def brute(n, length, arcs, capacities):
    m = len(arcs)
    best = (n, 0)
    for mask in range(1, 1 << m):
        loads = [0] * n
        weight = 0
        for i in range(m):
            if (mask >> i) & 1:
                start = arcs[i][0]
                w = arcs[i][1]
                weight += w
                for t in range(length):
                    loads[(start + t) % n] += 1
        valid = True
        for j in range(n):
            if loads[j] > capacities[j]:
                valid = False
                break
        if not valid:
            continue
        covered = 0
        for j in range(n):
            if loads[j] > 0:
                covered += 1
        candidate = (n - covered, weight)
        if candidate < best:
            best = candidate
    return best

def gen_small(rng):
    cases = [
        (1, 1, [], [1]),
        (1, 1, [[0, 5]], [1]),
        (1, 1, [[0, 5]], [0]),
        (2, 1, [[0, 3], [1, 4]], [1, 1]),
        (2, 2, [[0, 9]], [1, 1]),
        (2, 2, [[0, 9]], [1, 0]),
        (3, 2, [[0, 10], [1, 1], [2, 1]], [1, 1, 1]),
        (2, 1, [[0, 5], [0, 5], [1, 7]], [1, 1]),
        (4, 2, [[0, 1], [2, 1], [1, 100]], [1, 1, 1, 1]),
        (4, 2, [[0, 1], [2, 1]], [1, 1, 1, 1]),
        (4, 2, [[0, 1], [2, 1]], [1, 1, 0, 1]),
        (5, 3, [[0, 1], [2, 1], [4, 1]], [1, 1, 1, 1, 1]),
        (5, 2, [[0, 1], [2, 1], [4, 1]], [1, 1, 1, 1, 1]),
        (6, 3, [[0, 2], [3, 2], [1, 1]], [1, 1, 1, 1, 1, 1]),
        (6, 3, [[0, 2], [3, 2], [1, 1]], [1, 1, 1, 1, 1, 0]),
        (7, 4, [[0, 3], [3, 3], [6, 3]], [1, 1, 1, 1, 1, 1, 1]),
        (3, 3, [[0, 7]], [1, 1, 1]),
        (3, 3, [[0, 7]], [1, 1, 0]),
        (4, 1, [[0, 0], [1, 0], [2, 0], [3, 0]], [1, 1, 1, 1]),
        (4, 1, [[0, 10**9], [1, 10**9], [2, 10**9], [3, 10**9]], [1, 1, 1, 1]),
    ]
    while len(cases) < 30:
        n = rng.randint(1, 5)
        length = rng.randint(1, n)
        m = rng.randint(0, 5)
        arcs = [
            [rng.randint(0, n - 1), rng.choice([0, 1, 5, 10**9])]
            for _ in range(m)
        ]
        capacities = [rng.randint(0, 1) for _ in range(n)]
        cases.append((n, length, arcs, capacities))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 2500
        length = 30
        m = 2500
        arcs = [
            [rng.randint(0, n - 1), rng.randint(0, 10**9)]
            for _ in range(m)
        ]
        capacities = [rng.randint(0, 1) for _ in range(n)]
        cases.append((n, length, arcs, capacities))
    return cases
