SPEC = '''
weighted_interval_matching_count_color_xor_cover(intervals, weights, colors, bad_xor)

Return the number of maximum-weight valid sets of intervals.

Inputs:
- intervals: list of n integer tuples (left, right), with 0 <= left < right <= 10^9.
- weights: list of n integer weights, 0 <= weight <= 10^9.
- colors: list of n integer colors, 0 <= color <= 15.
- bad_xor: list of integers 0 <= x <= 15.

A set S of interval indices is valid iff:
1. For any i, j in S, the intervals do not overlap: right_i <= left_j or right_j <= left_i.
2. For any i, j in S, (colors[i] xor colors[j]) is not in bad_xor.

The weight of S is the sum of weights[i] for i in S. The empty set is valid with weight 0.
Return the number of valid sets S whose weight equals the maximum possible weight.

Input size limits: n <= 80, colors are 4-bit, bad_xor has length at most 16. The solution must handle the largest sizes in about a second.

Worked example:
intervals = [(0, 2), (1, 3), (2, 4)]
weights = [5, 4, 6]
colors = [1, 2, 3]
bad_xor = [1]

The only non-overlapping pair is intervals 0 and 2, with weight 5 + 6 = 11. Their colors are 1 and 3, and 1 xor 3 = 2, which is not in bad_xor. No larger valid set exists. Return 1.
'''

ENTRY = "weighted_interval_matching_count_color_xor_cover"


def brute(intervals, weights, colors, bad_xor):
    n = len(intervals)
    bad = set(bad_xor)
    best = 0
    count = 1  # empty set

    for mask in range(1, 1 << n):
        idxs = [i for i in range(n) if (mask >> i) & 1]
        total = 0
        ok = True

        for i in idxs:
            total += weights[i]

        for a in range(len(idxs)):
            li, ri = intervals[idxs[a]]
            for b in range(a + 1, len(idxs)):
                lj, rj = intervals[idxs[b]]
                if li < rj and lj < ri:
                    ok = False
                    break
            if not ok:
                break
        if not ok:
            continue

        for a in range(len(idxs)):
            for b in range(a + 1, len(idxs)):
                if (colors[idxs[a]] ^ colors[idxs[b]]) in bad:
                    ok = False
                    break
            if not ok:
                break
        if not ok:
            continue

        if total > best:
            best = total
            count = 1
        elif total == best:
            count += 1

    return count


def gen_small(rng):
    cases = [
        ([], [], [], []),
        ([(0, 1)], [5], [3], [1]),
        ([(0, 2), (1, 3)], [10, 10], [1, 1], [0]),
        ([(0, 2), (2, 4)], [5, 5], [1, 1], [0]),
        ([(0, 2), (2, 4)], [5, 5], [1, 2], [1]),
        ([(0, 2), (2, 4)], [7, 7], [1, 2], [3]),
        ([(0, 2), (2, 4)], [3, 9], [5, 5], [0]),
        ([(0, 2), (2, 4)], [4, 4], [15, 0], [15]),
        ([(0, 1), (1, 2), (2, 3)], [1, 2, 3], [0, 1, 2], []),
        ([(0, 1), (1, 2), (2, 3)], [1, 1, 1], [0, 1, 2], []),
    ]

    for _ in range(30):
        n = rng.randint(0, 5)
        intervals = []
        weights = []
        colors = []
        for _ in range(n):
            left = rng.randint(0, 5)
            right = left + rng.randint(1, 3)
            intervals.append((left, right))
            weights.append(rng.randint(0, 20))
            colors.append(rng.randint(0, 3))
        bad = [x for x in range(0, 4) if rng.random() < 0.3]
        cases.append((intervals, weights, colors, bad))

    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 80
        intervals = []
        weights = []
        colors = []
        for _ in range(n):
            left = rng.randint(0, 100)
            right = left + rng.randint(1, 6)
            intervals.append((left, right))
            weights.append(rng.randint(0, 1000))
            colors.append(rng.randint(0, 15))
        bad = sorted({rng.randint(0, 15) for _ in range(4)})
        cases.append((intervals, weights, colors, bad))
    return cases
