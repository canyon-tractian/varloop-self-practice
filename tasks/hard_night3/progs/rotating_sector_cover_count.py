import random

SPEC = '''
rotating_sector_cover_count(colors, span, caps, budgets)

Points are indexed 0..n-1, where n = len(colors). Each point i has color colors[i], and colors[i] is in [0, k), where k = len(caps).

A sector arc is defined by a start index i in [0, n). Arc i covers points i, i+1, ..., min(n-1, i + span - 1). span is an integer >= 1.

A covering is a subset S of arc indices such that every point 0..n-1 is covered by at least one arc in S.

For each color c in [0, k), let touch_c(S) be the number of arcs in S that cover at least one point of color c. The covering must satisfy touch_c(S) <= caps[c] for every c.

For each budget b in budgets, return the number of coverings whose size |S| is at most b. If b < 0, the answer for that budget is 0.

Return a list of integers, one per budget, in the same order as budgets.

Input limits: n <= 80, k <= 3, span <= 3, caps entries are integers 0..3, budgets has length at most 12, and each budget is an integer from -1 to n. A good solution must handle the largest sizes in about one second.

Worked example:
colors = [0, 1, 0]
span = 2
caps = [2, 1]
budgets = [1, 2, 3]

Arc 0 covers points 0,1 and touches colors {0,1}.
Arc 1 covers points 1,2 and touches colors {1,0}.
Arc 2 covers point 2 and touches color {0}.

The only valid covering is {0, 2}: it covers all points, touches color 0 twice and color 1 once, satisfying caps = [2,1]. Its size is 2.
Therefore the returned list is [0, 1, 1].
'''

ENTRY = "rotating_sector_cover_count"


def brute(colors, span, caps, budgets):
    n = len(colors)
    k = len(caps)
    arcs = [list(range(i, min(n, i + span))) for i in range(n)]
    arc_colors = [set(colors[j] for j in arcs[i]) for i in range(n)]

    result = []
    for b in budgets:
        count = 0
        for mask in range(0, 1 << n):
            chosen = [i for i in range(n) if (mask >> i) & 1]
            if len(chosen) > b:
                continue
            covered = [False] * n
            touch = [0] * k
            for i in chosen:
                for j in arcs[i]:
                    covered[j] = True
                for c in arc_colors[i]:
                    touch[c] += 1
            if all(covered) and all(touch[c] <= caps[c] for c in range(k)):
                count += 1
        result.append(count)
    return result


def gen_small(rng):
    tuples = [
        ([], 1, [], [0, 1]),
        ([0], 1, [1], [0, 1, 2]),
        ([0], 3, [0], [0, 1]),
        ([0, 0], 1, [2], [0, 1, 2]),
        ([0, 0], 2, [1], [1, 2]),
        ([0, 1, 0], 2, [2, 1], [1, 2, 3]),
        ([0, 1, 0], 2, [2, 1], [-1, 0, 2]),
        ([0, 1, 0], 3, [2, 1], [2, 3]),
        ([0, 1], 2, [1, 1], [1, 2]),
        ([0, 1, 0, 1], 2, [2, 2], [2, 3, 4]),
        ([0, 0, 1, 1], 2, [1, 1], [2, 3, 4]),
        ([0, 1, 2], 2, [1, 1, 1], [2, 3]),
        ([0, 0, 0, 0], 2, [1, 0], [1, 2, 3]),
        ([1, 1, 0], 2, [1, 2], [1, 2, 3]),
        ([0, 1, 0, 1, 0], 3, [2, 2], [2, 3, 4, 5]),
    ]
    while len(tuples) < 30:
        n = rng.randint(0, 8)
        k = rng.randint(1, 3)
        colors = [rng.randrange(k) for _ in range(n)]
        span = rng.randint(1, 3)
        caps = [rng.randint(0, 3) for _ in range(k)]
        budgets = [rng.randint(-1, n + 1) for _ in range(rng.randint(1, 4))]
        tuples.append((colors, span, caps, budgets))
    return tuples


def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 80
        k = 3
        colors = [rng.randrange(k) for _ in range(n)]
        span = 3
        caps = [3, 2, 2]
        budgets = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 15]
        tuples.append((colors, span, caps, budgets))
    return tuples
