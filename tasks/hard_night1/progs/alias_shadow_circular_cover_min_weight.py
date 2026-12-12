SPEC = '''
alias_shadow_circular_cover_min_weight(n, candidates, forced)

You are given a circle of n positions, numbered 0 through n-1 clockwise.
Each candidate arc is a tuple (l, r, w). It covers the positions
l, l+1, ..., r clockwise, inclusive, with positions taken modulo n.
If l == r, the arc covers only position l. If r is the position immediately
counterclockwise from l, the arc covers all n positions. w is a positive integer weight.

The forced list contains positions that must be covered by at least one selected
candidate arc. Choose a subset of candidate arcs such that:
1. Every forced position is covered.
2. The union of the selected arcs is a circular interval: all selected positions
   can be listed consecutively around the circle, possibly wrapping around the
   position 0 boundary. The union may also be all n positions.
3. The total weight of the selected arcs is minimized.

Return the minimum total weight. If no subset satisfies the rules, return -1.
If forced is empty, return 0. Ties in weight do not matter; return the weight only.

Input limits:
- 1 <= n <= 120.
- 0 <= len(candidates) <= 180.
- 0 <= len(forced) <= 60, and forced positions are distinct.
- 1 <= w <= 1000.
- A solution must handle the largest inputs in about one second.

Worked example:
alias_shadow_circular_cover_min_weight(5, [(0, 2, 5), (2, 4, 3), (0, 4, 10)], [0, 4]) == 8
Reason: select the first two arcs; their union is positions 0, 1, 2, 3, 4,
which is a circular interval, covers forced positions 0 and 4, and has weight 5 + 3 = 8.
'''

ENTRY = "alias_shadow_circular_cover_min_weight"


def brute(n, candidates, forced):
    def is_circular_interval(union):
        if all(union):
            return True
        if not any(union):
            return False
        transitions = 0
        for i in range(n):
            if union[i] != union[(i - 1) % n]:
                transitions += 1
        return transitions <= 2

    if not forced:
        return 0

    forced_set = set(forced)
    m = len(candidates)
    best = None

    for mask in range(1, 1 << m):
        union = [False] * n
        weight = 0
        for i in range(m):
            if (mask >> i) & 1:
                l, r, w = candidates[i]
                weight += w
                length = (r - l) % n + 1
                for k in range(length):
                    union[(l + k) % n] = True

        if any(not union[p] for p in forced_set):
            continue
        if not is_circular_interval(union):
            continue
        if best is None or weight < best:
            best = weight

    return -1 if best is None else best


def gen_small(rng):
    return [
        (1, [(0, 0, 5)], [0]),
        (1, [(0, 0, 7)], []),
        (3, [], [0]),
        (3, [(0, 2, 4)], [0, 1, 2]),
        (4, [(0, 1, 2), (2, 3, 3)], [0, 3]),
        (5, [(0, 2, 5), (2, 4, 3), (0, 4, 10)], [0, 4]),
        (5, [(0, 1, 1), (2, 3, 1)], [0, 3]),
        (5, [(0, 1, 1), (2, 3, 1)], [0, 4]),
        (6, [(4, 1, 7)], [4, 1]),
        (6, [(4, 1, 7), (0, 2, 6)], [4, 2]),
        (5, [(0, 2, 6), (2, 4, 6), (0, 4, 12)], [0, 4]),
        (2, [(0, 1, 100), (1, 0, 100)], [0, 1]),
        (2, [(0, 0, 3), (1, 1, 4)], [0, 1]),
        (3, [(0, 2, 9)], [1]),
        (4, [(0, 0, 1), (1, 1, 1), (2, 2, 1), (3, 3, 1)], [0, 3]),
        (4, [(0, 0, 1), (1, 1, 1), (2, 2, 1), (3, 3, 1)], [0, 2]),
        (5, [(0, 4, 8)], [2]),
        (5, [(0, 1, 2), (1, 2, 2), (2, 3, 2), (3, 4, 2), (4, 0, 2)], [0, 2, 4]),
        (5, [(0, 0, 1), (2, 2, 1)], [0, 2]),
        (6, [(0, 1, 1), (3, 4, 1)], [0, 4]),
        (6, [(5, 1, 2)], [5, 1]),
        (7, [(6, 2, 5)], [6, 2]),
        (8, [(0, 3, 10), (4, 7, 10)], [0, 7]),
        (8, [(7, 3, 10)], [7, 3]),
        (5, [(0, 2, 4), (1, 3, 4)], [0, 3]),
        (5, [(0, 2, 4), (1, 3, 4)], [0, 4]),
        (5, [(4, 2, 4)], [4, 2]),
        (3, [(0, 2, 1), (0, 2, 2)], [0]),
        (4, [(0, 1, 3), (1, 2, 3), (2, 3, 3), (3, 0, 3)], [0, 2]),
        (6, [(0, 5, 50), (1, 0, 40)], [0, 5]),
    ]


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 120
        candidates = []
        for _ in range(180):
            l = rng.randrange(n)
            r = rng.randrange(n)
            w = rng.randint(1, 1000)
            candidates.append((l, r, w))
        forced = sorted(rng.sample(range(n), 60))
        cases.append((n, candidates, forced))
    return cases
