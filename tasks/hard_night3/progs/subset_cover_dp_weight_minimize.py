import itertools

SPEC = '''
subset_cover_dp_weight_minimize(n, items, capacity)

You are given n constraints labeled 0 through n-1. Each item is a tuple
(weight, size, covers), where weight and size are nonnegative integers and
covers is a nonempty list of constraint labels.

Choose any subset of the items at most once. Every constraint must be covered
exactly once by the chosen items, and the sum of the chosen items' sizes must
not exceed capacity. Minimize the sum of the chosen items' weights.

Return the minimum possible total weight as an integer, or None if no such
subset exists.

Input size limits:
- 0 <= n <= 16
- 0 <= len(items) <= 30
- 0 <= capacity <= 16
- weights and sizes are integers from 0 to 100
- each item's covers list is nonempty and contains labels from 0 to n-1

The solution must handle the largest inputs in about one second.

Worked example:
subset_cover_dp_weight_minimize(
    2,
    [(10, 2, [0, 1]), (6, 1, [0]), (7, 1, [1])],
    2
)
returns 10, because the item covering both constraints has weight 10 and size 2,
while covering the two constraints separately costs 6 + 7 = 13.
'''

ENTRY = "subset_cover_dp_weight_minimize"

def brute(n, items, capacity):
    full = (1 << n) - 1
    best = None
    for size in range(len(items) + 1):
        for idxs in itertools.combinations(range(len(items)), size):
            mask = 0
            used = 0
            weight = 0
            ok = True
            for i in idxs:
                w, s, covers = items[i]
                c = 0
                for label in covers:
                    c |= 1 << label
                if c & mask:
                    ok = False
                    break
                mask |= c
                used += s
                weight += w
                if used > capacity:
                    ok = False
                    break
            if ok and mask == full:
                if best is None or weight < best:
                    best = weight
    return best

def gen_small(rng):
    cases = [
        (0, [], 0),
        (1, [(5, 1, [0])], 1),
        (1, [(5, 2, [0])], 1),
        (1, [(5, 1, [0])], 0),
        (2, [(6, 1, [0]), (7, 1, [1])], 2),
        (2, [(10, 2, [0, 1]), (6, 1, [0]), (7, 1, [1])], 2),
        (2, [(10, 2, [0, 1]), (6, 1, [0]), (7, 1, [1])], 1),
        (2, [(4, 1, [0]), (4, 1, [0]), (9, 1, [1])], 2),
        (3, [(1, 1, [0]), (2, 1, [1]), (3, 1, [2])], 3),
        (3, [(100, 1, [0, 1, 2]), (1, 1, [0]), (2, 1, [1]), (3, 1, [2])], 3),
        (2, [(8, 1, [0, 1]), (8, 1, [0, 1])], 1),
        (4, [(0, 1, [0]), (0, 1, [1]), (0, 1, [2]), (0, 1, [3])], 4),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 4)
        if n == 0:
            cases.append((0, [], rng.randint(0, 2)))
            continue
        m = rng.randint(0, 6)
        capacity = rng.randint(0, 4)
        items = []
        for _ in range(m):
            k = rng.randint(1, n)
            covers = rng.sample(list(range(n)), k)
            items.append((rng.randint(0, 20), rng.randint(1, 2), covers))
        cases.append((n, items, capacity))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 16
        m = 30
        capacity = 16
        items = []
        for c in range(n):
            items.append((rng.randint(1, 50), 1, [c]))
        for _ in range(m - n):
            k = rng.randint(1, 3)
            covers = rng.sample(list(range(n)), k)
            items.append((rng.randint(1, 80), 1, covers))
        cases.append((n, items, capacity))
    return cases
