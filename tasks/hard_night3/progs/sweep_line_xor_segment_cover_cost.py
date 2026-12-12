SPEC = """
sweep_line_xor_segment_cover_cost(intervals, n_points, target_xor)

You are given a list of intervals on the integer line and a target xor value.
Each interval is a list [l, r, label, cost], where 1 <= l <= r <= n_points,
label is an integer in {0, 1, 2, 3}, and cost is a positive integer.

Choose a subset of the intervals such that every integer point p with
1 <= p <= n_points is covered at least once, and the xor of the labels of the
chosen intervals equals target_xor. Return the minimum possible sum of the
chosen costs. If no such subset exists, return -1.

Rules:
- intervals may be empty.
- n_points may be 0; then the empty cover is valid only when target_xor == 0.
- labels and target_xor are in {0, 1, 2, 3}.
- costs are positive integers.
- Return a single integer.

Input limits:
- n_points up to 1500.
- len(intervals) up to 4000.
- costs up to 10**9.
- The solution must handle the largest sizes in about a second.

Worked example:
intervals = [[1, 2, 1, 5], [2, 3, 2, 7], [1, 3, 3, 100]]
n_points = 3
target_xor = 3
Answer: 12
Reason: choose the first two intervals; they cover points 1, 2, and 3, their
labels xor to 1 ^ 2 = 3, and their cost is 5 + 7 = 12.
"""

ENTRY = "sweep_line_xor_segment_cover_cost"


def brute(intervals, n_points, target_xor):
    if n_points == 0:
        return 0 if target_xor == 0 else -1

    n = len(intervals)
    best = None
    for mask in range(1, 1 << n):
        covered = [False] * (n_points + 1)
        xor = 0
        cost = 0
        for i in range(n):
            if (mask >> i) & 1:
                l, r, label, c = intervals[i]
                xor ^= label
                cost += c
                for p in range(l, r + 1):
                    covered[p] = True
        if all(covered[1:]) and xor == target_xor:
            if best is None or cost < best:
                best = cost
    return best if best is not None else -1


def gen_small(rng):
    cases = [
        ([], 1, 0),
        ([], 0, 0),
        ([], 0, 1),
        ([[1, 1, 0, 5]], 1, 0),
        ([[1, 1, 1, 5]], 1, 0),
        ([[1, 1, 3, 7]], 1, 3),
        ([[1, 2, 1, 10], [2, 3, 2, 20]], 3, 3),
        ([[1, 2, 0, 10], [1, 2, 0, 10]], 2, 0),
        ([[1, 2, 1, 10], [1, 2, 2, 10]], 2, 3),
        ([[1, 3, 2, 10 ** 9]], 3, 2),
        ([[1, 3, 3, 10 ** 9]], 3, 3),
        ([[1, 1, 0, 1]], 2, 0),
        ([[1, 2, 1, 5], [2, 3, 1, 5]], 3, 0),
        ([[1, 3, 3, 4]], 3, 1),
        ([[1, 2, 1, 3], [2, 3, 1, 4]], 3, 0),
        ([[1, 2, 2, 8], [2, 3, 2, 9]], 3, 0),
        ([[1, 3, 0, 6]], 3, 0),
        ([[1, 3, 1, 6]], 3, 1),
    ]
    for _ in range(18):
        n_points = rng.randint(1, 6)
        n = rng.randint(0, 8)
        intervals = []
        for _ in range(n):
            l = rng.randint(1, n_points)
            r = rng.randint(l, n_points)
            label = rng.randint(0, 3)
            cost = rng.randint(1, 20)
            intervals.append([l, r, label, cost])
        target_xor = rng.randint(0, 3)
        cases.append((intervals, n_points, target_xor))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n_points = 1500
        intervals = [[1, n_points, 0, 1000]]
        for _ in range(3999):
            l = rng.randint(1, n_points)
            r = rng.randint(l, n_points)
            label = rng.randint(0, 3)
            cost = rng.randint(1, 10 ** 6)
            intervals.append([l, r, label, cost])
        target_xor = rng.randint(0, 3)
        cases.append((intervals, n_points, target_xor))
    return cases
