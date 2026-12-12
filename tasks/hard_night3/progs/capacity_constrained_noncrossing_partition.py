import random

SPEC = '''
capacity_constrained_noncrossing_partition(items, depth_capacity, xor_allowed)

items is a list of tuples (left, right, weight, xor, depth), where left < right.
Each item may be left unpaired or paired with exactly one other item.
A pair is valid only if:
  1. The two intervals are noncrossing: they are either disjoint or one contains the other.
     Crossing means left1 < left2 < right1 < right2 or left2 < left1 < right2 < right1.
  2. All selected intervals are pairwise noncrossing.
  3. xor1 ^ xor2 is present in xor_allowed.
  4. The pair depth is min(depth1, depth2), and for each depth d at most
     depth_capacity[d] pairs may have pair depth d.
The weight of a pair is weight1 + weight2. Unpaired items contribute 0.
Return the maximum total weight achievable by any valid set of pairs.
If no valid pair exists, return 0.

Input size limits: len(items) <= 20, depths are 0..3, xor values are 0..15,
weights are integers, depth_capacity has length 4, and xor_allowed is a list of
integers. A correct solution must handle the largest inputs in about one second.

Worked example:
items = [
    (0, 10, 5, 0, 0),
    (1, 2, 1, 0, 1),
    (3, 4, 2, 0, 0),
    (5, 6, 3, 1, 0),
]
depth_capacity = [1, 1, 0, 0]
xor_allowed = [0]
The best valid pair is (0, 10, 5, 0, 0) with (3, 4, 2, 0, 0): nested, xor 0,
pair depth 0, weight 7. Return 7.
'''

ENTRY = "capacity_constrained_noncrossing_partition"


def _noncrossing(a, b):
    l1, r1 = a[0], a[1]
    l2, r2 = b[0], b[1]
    return not ((l1 < l2 < r1 < r2) or (l2 < l1 < r2 < r1))


def _capacity(depth_capacity, d):
    if d < 0 or d >= len(depth_capacity):
        return 0
    return depth_capacity[d]


def brute(items, depth_capacity, xor_allowed):
    n = len(items)
    best = 0

    def rec(remaining, selected, used_depth, total):
        nonlocal best
        if not remaining:
            if total > best:
                best = total
            return
        i = remaining[0]
        for j in remaining[1:]:
            rest = [x for x in remaining if x != i and x != j]
            a, b = items[i], items[j]
            if not _noncrossing(a, b):
                continue
            if (a[3] ^ b[3]) not in xor_allowed:
                continue
            d = min(a[4], b[4])
            if used_depth[d] >= _capacity(depth_capacity, d):
                continue
            ok = True
            for k in selected:
                if not _noncrossing(a, items[k]) or not _noncrossing(b, items[k]):
                    ok = False
                    break
            if not ok:
                continue
            used2 = list(used_depth)
            used2[d] += 1
            rec(rest, selected + [i, j], used2, total + a[2] + b[2])

    for mask in range(1, 1 << n):
        idxs = [i for i in range(n) if (mask >> i) & 1]
        if len(idxs) % 2:
            continue
        rec(idxs, [], [0] * len(depth_capacity), 0)
    return best


def gen_small(rng):
    cases = [
        ([], [0, 0, 0], [0]),
        ([(0, 1, 5, 0, 0)], [1, 1, 1], [0]),
        ([(0, 10, 5, 0, 0), (1, 2, 1, 0, 1)], [1, 1, 1], [0]),
        ([(0, 10, 5, 0, 0), (1, 2, 1, 0, 1)], [0, 1, 1], [0]),
        ([(0, 10, 5, 0, 0), (1, 2, 1, 0, 1)], [1, 1, 1], [1]),
        ([(0, 10, 5, 0, 0), (1, 2, 1, 0, 1), (3, 4, 2, 0, 0)], [2, 1, 1], [0]),
        ([(0, 5, 9, 0, 0), (2, 7, 8, 0, 0)], [1, 1, 1], [0]),
        ([(0, 1, 4, 0, 0), (2, 3, 5, 0, 0)], [1, 1, 1], [0]),
        ([(0, 10, 4, 0, 0), (1, 2, 5, 0, 1)], [1, 1, 1], [0]),
        ([(0, 1, 4, 0, 0), (2, 3, 5, 0, 0), (4, 5, 6, 0, 0), (6, 7, 7, 0, 0)], [1, 0, 0], [0]),
        ([(0, 1, 4, 1, 0), (2, 3, 5, 2, 0)], [1, 1, 1], [3]),
        ([(0, 1, 4, 1, 0), (2, 3, 5, 2, 0)], [1, 1, 1], [0]),
        ([(0, 1, -5, 0, 0), (2, 3, -6, 0, 0)], [1, 1, 1], [0]),
        ([(0, 1, 5, 0, 0), (2, 3, 5, 0, 0)], [1, 1, 1], [0]),
        ([(0, 1, 3, 15, 0), (2, 3, 4, 15, 0)], [1, 1, 1], [0]),
        ([(0, 1, 3, 0, 2), (2, 3, 4, 0, 2)], [0, 0, 1], [0]),
        ([(0, 1, 3, 0, 2), (2, 3, 4, 0, 2)], [0, 0, 0], [0]),
        ([(0, 1, 2, 7, 0), (2, 3, 3, 8, 0)], [1, 1, 1], [15]),
        ([(0, 1, 9, 0, 1)], [1, 1, 1], [0]),
        ([(0, 1, 9, 0, 0), (2, 3, 9, 0, 0)], [1, 1, 1], []),
    ]

    for _ in range(12):
        n = rng.randint(0, 6)
        items = []
        for _ in range(n):
            left = rng.randint(0, 20)
            right = left + rng.randint(1, 5)
            items.append((left, right, rng.randint(-5, 10), rng.randint(0, 3), rng.randint(0, 2)))
        depth_capacity = [rng.randint(0, 2) for _ in range(3)]
        xor_allowed = [x for x in range(4) if rng.random() < 0.6]
        cases.append((items, depth_capacity, xor_allowed))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        items = []
        for _ in range(20):
            left = rng.randint(0, 100)
            right = left + rng.randint(1, 20)
            items.append((left, right, rng.randint(-10, 20), rng.randint(0, 15), rng.randint(0, 3)))
        depth_capacity = [4, 4, 4, 4]
        xor_allowed = [0, 1, 2, 3]
        cases.append((items, depth_capacity, xor_allowed))
    return cases
