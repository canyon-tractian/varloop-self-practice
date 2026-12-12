import math

SPEC = '''
partition_scalar_under_gcd_budget(xs, budget)

Partition the given positive integers into nonempty groups. Each element appears in exactly one group.

For a group S:
- gcd(S) is the gcd of all elements of S.
- cost(S) is sum(S) / gcd(S), which is always an integer.
- The gcd budget used by a partition is sum(gcd(S) for S in partition).

A partition is feasible when sum(gcd(S) for S in partition) <= budget.
The objective is max(cost(S) for S in partition).
Return the minimum feasible objective value. Return None when no feasible partition exists.
For an empty input list, return 0.

Input limits:
- 0 <= len(xs) <= 12.
- Each element of xs is a positive integer at most 10^9.
- 0 <= budget <= sum(xs).
- The solution must handle the largest allowed sizes in about one second.

Example:
partition_scalar_under_gcd_budget([6, 9, 15], 3) == 10
'''

ENTRY = "partition_scalar_under_gcd_budget"

def brute(xs, budget):
    xs = list(xs)
    if not xs:
        return 0

    best = None
    groups = []

    def rec(items):
        nonlocal best
        if not items:
            used = 0
            worst = 0
            for g in groups:
                g0 = 0
                for v in g:
                    g0 = math.gcd(g0, v)
                used += g0
                c = sum(g) // g0
                if c > worst:
                    worst = c
            if used <= budget:
                if best is None or worst < best:
                    best = worst
            return

        x = items[0]
        rest = items[1:]
        for i in range(len(groups)):
            groups[i].append(x)
            rec(rest)
            groups[i].pop()
        groups.append([x])
        rec(rest)
        groups.pop()

    rec(xs)
    return best

def gen_small(rng):
    return [
        ([], 0),
        ([], 10),
        ([7], 7),
        ([7], 6),
        ([7], 100),
        ([10 ** 9], 10 ** 9),
        ([10 ** 9], 10 ** 9 - 1),
        ([1, 1, 1, 1, 1, 1], 1),
        ([2, 2, 2, 2, 2], 2),
        ([6, 9, 15], 3),
        ([6, 9, 15], 2),
        ([6, 9, 15], 18),
        ([2, 4, 8], 2),
        ([4, 6, 9], 3),
        ([1, 2, 3, 4], 1),
        ([5, 10, 15, 20], 5),
        ([2, 3, 5, 7], 0),
        ([12, 18, 24], 6),
        ([8, 12, 20], 4),
        ([9, 12, 15], 3),
        ([6, 8, 10], 2),
        ([10, 15, 20], 5),
        ([14, 21, 35], 7),
        ([6, 10, 14], 2),
        ([9, 15, 21], 3),
        ([4, 8, 12, 16], 4),
        ([6, 12, 18, 24], 6),
        ([2, 4, 6, 8, 10], 2),
        ([3, 6, 9, 12], 3),
        ([5, 10, 15, 20, 25], 5),
        ([6, 10, 15, 30], 1),
    ]

def gen_large(rng):
    return [
        ([6, 10, 15, 14, 21, 22, 26, 33, 35, 38, 39, 55], 3),
        ([4, 6, 9, 10, 14, 15, 21, 22, 25, 27, 28, 33], 3),
        ([8, 12, 18, 20, 24, 30, 35, 42, 45, 56, 63, 70], 3),
    ]
