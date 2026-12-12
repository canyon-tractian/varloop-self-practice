SPEC = '''
circular_assignment_max_gap(points, circumference)

You are given n integer points on a circle of integer circumference `circumference`. Each point coordinate is in [0, circumference). Points may be unsorted and may repeat.

If n is odd, return (None, []). If n == 0, return (0, []). Otherwise pair all points into n/2 pairs. For a pair (i, j), let a = points[i] and b = points[j]. The gap between the pair is the shorter circular distance: d = abs(a - b) % circumference; if d > circumference - d, d = circumference - d. The objective is to choose a perfect matching minimizing the maximum pair gap.

Return a tuple (gap, pairing), where gap is the minimax integer gap and pairing is a list of [i, j] pairs with i < j, using indices into the original `points` list, sorted by first index and then second index. Any pairing achieving the minimax gap is accepted.

Input limits: 0 <= len(points) <= 200; 1 <= circumference <= 10^9; 0 <= points[i] < circumference. The solution must handle the largest inputs in about one second.

Worked example: circular_assignment_max_gap([0, 10, 20, 30], 40) returns (10, [[0, 1], [2, 3]]). One optimal pairing is (0, 10) and (20, 30), each with gap 10; no pairing can make the maximum gap smaller than 10.
'''

ENTRY = "circular_assignment_max_gap"

def brute(points, circumference):
    n = len(points)
    if n == 0:
        return (0, [])
    if n % 2 == 1:
        return (None, [])

    circ = circumference

    def gap(i, j):
        a = points[i]
        b = points[j]
        d = abs(a - b) % circ
        if d > circ - d:
            d = circ - d
        return d

    used = [False] * n
    pairing = []
    best = [None]
    best_pairing = [None]

    def rec():
        i = -1
        for k in range(n):
            if not used[k]:
                i = k
                break
        if i == -1:
            m = 0
            for p, q in pairing:
                m = max(m, gap(p, q))
            if best[0] is None or m < best[0]:
                best[0] = m
                best_pairing[0] = [list(p) for p in pairing]
            return
        for j in range(i + 1, n):
            if used[j]:
                continue
            used[i] = True
            used[j] = True
            pairing.append((i, j))
            rec()
            pairing.pop()
            used[i] = False
            used[j] = False

    rec()
    return (best[0], best_pairing[0])

def gen_small(rng):
    return [
        ([], 10),
        ([5], 10),
        ([0, 5], 10),
        ([0, 1, 2, 3], 10),
        ([0, 10, 20, 30], 40),
        ([0, 20, 10, 30], 40),
        ([3, 3, 7, 7], 10),
        ([0, 5, 10, 15], 20),
        ([0, 1, 2, 3, 4, 5], 6),
        ([0, 2, 4, 6], 8),
        ([0, 3, 6, 9], 12),
        ([0, 4, 8, 12], 16),
        ([0, 5, 10, 15], 25),
        ([0, 7, 14, 21], 28),
        ([0, 1, 2, 3, 4, 5, 6, 7], 8),
        ([0, 4, 8, 12, 16, 20], 24),
        ([0, 2, 4, 6, 8, 10], 12),
        ([0, 1, 3, 5, 7, 9], 10),
        ([0, 9, 1, 8, 2, 7], 10),
        ([0, 5, 10, 15, 20, 25], 30),
        ([0, 1, 2, 3, 4, 5, 6, 7, 8, 9], 10),
        ([0, 5, 10, 15, 20, 25, 30, 35], 40),
        ([0, 6, 12, 18, 24, 30], 36),
        ([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11], 12),
        ([0, 2, 4, 6, 8, 10, 12, 14], 16),
        ([0, 3, 6, 9, 12, 15], 18),
        ([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13], 14),
        ([0, 9], 10),
        ([0, 5, 9, 4], 10),
    ]

def gen_large(rng):
    cases = []
    for circ in (1_000_000_007, 999_999_937, 1_000_000_003):
        points = list(rng.sample(range(circ), 200))
        cases.append((points, circ))
    return cases
