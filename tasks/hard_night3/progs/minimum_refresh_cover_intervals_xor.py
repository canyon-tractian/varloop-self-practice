import random
import itertools

SPEC = '''
minimum_refresh_cover_intervals_xor(intervals, weights, xor_colors, banned_parity)

You are given candidate intervals. Each candidate interval is also an arc candidate with a nonnegative integer weight and a nonnegative integer xor color. Choose a subset S of candidate intervals to use as arcs.

Rules:
- Coverage: every candidate interval c must be contained in at least one selected arc a in S, meaning a.left <= c.left and a.right >= c.right.
- Xor uniqueness: no two selected arcs may have the same xor color.
- Parity order: sort selected arcs by (left, right). The parity of an arc is its left endpoint modulo 2. For adjacent selected arcs a_i and a_{i+1}, the ordered pair (parity(a_i), parity(a_{i+1})) must not equal banned_parity.
- Minimize the sum of weights of selected arcs.

Return the minimum total weight as an integer, or -1 if no subset satisfies all rules.

Input limits:
- 0 <= len(intervals) <= 2000.
- 0 <= left <= right <= 10^9.
- 0 <= weight <= 10^9.
- 0 <= xor_color < 2^31.
- banned_parity is a tuple of two values from {0, 1}.
- The solution must handle the largest sizes in about one second.

Worked example:
intervals = [[0, 10], [2, 8], [4, 6]]
weights = [5, 3, 1]
xor_colors = [7, 7, 9]
banned_parity = (0, 1)

The only arc containing [0, 10] is [0, 10], so it must be selected. Selecting [0, 10] also covers [2, 8] and [4, 6]. The xor colors of [0, 10] and [2, 8] are both 7, so they cannot both be selected, but [0, 10] alone is enough. The minimum weight is 5.
'''

ENTRY = "minimum_refresh_cover_intervals_xor"

def brute(intervals, weights, xor_colors, banned_parity):
    n = len(intervals)
    best = None
    for size in range(0, n + 1):
        for idxs in itertools.combinations(range(n), size):
            selected = [intervals[i] for i in idxs]
            # Coverage by containment.
            ok = True
            for c in intervals:
                if not any(a[0] <= c[0] and a[1] >= c[1] for a in selected):
                    ok = False
                    break
            if not ok:
                continue
            # Xor uniqueness.
            colors = [xor_colors[i] for i in idxs]
            if len(set(colors)) != len(colors):
                continue
            # Adjacent parity constraint after sorting by (left, right).
            ordered = sorted((intervals[i] for i in idxs), key=lambda a: (a[0], a[1]))
            ok = True
            for a, b in zip(ordered, ordered[1:]):
                if (a[0] % 2, b[0] % 2) == tuple(banned_parity):
                    ok = False
                    break
            if not ok:
                continue
            total = sum(weights[i] for i in idxs)
            if best is None or total < best:
                best = total
    return -1 if best is None else best

def gen_small(rng):
    cases = [
        ([], [], [], (0, 1)),
        ([[3, 7]], [5], [9], (0, 1)),
        ([[0, 1]], [5], [9], (0, 0)),
        ([[0, 5], [10, 15]], [4, 6], [7, 7], (0, 1)),
        ([[0, 5], [11, 15]], [4, 6], [1, 2], (0, 1)),
        ([[0, 5], [6, 10]], [4, 6], [1, 2], (0, 1)),
        ([[0, 10], [2, 8], [4, 6]], [5, 3, 1], [7, 7, 9], (0, 1)),
        ([[0, 10], [0, 10]], [5, 5], [1, 2], (0, 1)),
        ([[0, 10], [0, 10], [2, 8]], [5, 1, 1], [7, 7, 9], (0, 1)),
        ([[1, 5], [3, 7]], [2, 3], [1, 2], (1, 1)),
        ([[0, 4], [1, 5], [2, 6]], [1, 2, 3], [1, 2, 3], (0, 1)),
        ([[0, 10], [1, 2], [3, 4]], [9, 1, 1], [5, 6, 7], (0, 1)),
        ([[0, 10], [0, 10], [0, 10]], [3, 2, 1], [8, 8, 8], (0, 1)),
        ([[0, 2], [2, 4], [4, 6]], [1, 1, 1], [1, 2, 3], (0, 1)),
        ([[0, 10], [5, 15]], [7, 8], [4, 4], (1, 0)),
        ([[0, 10], [1, 9], [2, 8]], [10, 1, 1], [1, 2, 3], (0, 1)),
        ([[0, 10], [2, 8], [4, 6], [3, 7]], [9, 2, 1, 2], [1, 2, 3, 4], (1, 0)),
        ([[0, 1], [1, 2], [2, 3]], [1, 1, 1], [1, 1, 1], (0, 1)),
        ([[0, 10], [0, 10], [0, 10], [0, 10]], [4, 3, 2, 1], [9, 8, 7, 6], (1, 1)),
        ([[0, 5], [5, 10], [10, 15]], [2, 2, 2], [1, 2, 3], (0, 0)),
        ([[0, 10], [0, 10], [0, 10]], [1, 1, 1], [5, 5, 6], (0, 1)),
        ([[0, 3], [4, 7], [8, 11]], [5, 5, 5], [1, 2, 3], (1, 1)),
        ([[0, 10], [2, 8], [4, 6], [5, 5]], [8, 3, 2, 1], [1, 2, 3, 4], (0, 0)),
        ([[0, 10], [1, 9], [2, 8], [3, 7]], [4, 3, 2, 1], [1, 2, 3, 4], (0, 1)),
        ([[0, 10], [0, 10], [0, 10], [0, 10]], [9, 8, 7, 6], [1, 2, 3, 4], (1, 0)),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 4)
        intervals = []
        weights = []
        xor_colors = []
        for _ in range(n):
            left = rng.randint(0, 5)
            right = left + rng.randint(0, 4)
            intervals.append([left, right])
            weights.append(rng.randint(0, 10))
            xor_colors.append(rng.randint(0, 3))
        banned = (rng.randint(0, 1), rng.randint(0, 1))
        cases.append((intervals, weights, xor_colors, banned))
    return cases[:30]

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 2000
        intervals = [[5, 10] for _ in range(n)]
        weights = [rng.randint(1, 10 ** 9) for _ in range(n)]
        xor_colors = [rng.randint(0, 2 ** 31 - 1) for _ in range(n)]
        banned = (rng.randint(0, 1), rng.randint(0, 1))
        cases.append((intervals, weights, xor_colors, banned))
    return cases
