import random

SPEC = '''xor_dominance_count_threshold_batch(points, intervals) -> list[int].

points is a list of 2-element lists [x, y]. For every unordered pair of distinct points i < j, compute the pointwise xor (x_i xor x_j, y_i xor y_j), then compute its xor-dominance value z = (x_i xor x_j) xor (y_i xor y_j). For each interval [lo, hi] in intervals, count how many pairs have lo <= z <= hi. Return a list of integers, one count per interval, in the same order as intervals.

Rules:
- Pairs are unordered and use i < j.
- Empty points, one point, duplicate points, and empty intervals are valid inputs.
- Intervals satisfy 0 <= lo <= hi.
- Constraints: 0 <= len(points) <= 4000, 0 <= len(intervals) <= 80, 0 <= x, y < 2^20, and 0 <= lo <= hi < 2^20.
- The solution must handle the largest sizes in about a second.

Worked example:
points = [[1, 2], [3, 1], [1, 1]]
intervals = [[0, 3], [4, 7]]
Pair z values are: (0,1): 1, (0,2): 3, (1,2): 2.
Return [3, 0].'''

ENTRY = "xor_dominance_count_threshold_batch"

def brute(points, intervals):
    pts = [(int(p[0]), int(p[1])) for p in points]
    zvals = []
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            z = (pts[i][0] ^ pts[j][0]) ^ (pts[i][1] ^ pts[j][1])
            zvals.append(z)
    out = []
    for iv in intervals:
        lo, hi = int(iv[0]), int(iv[1])
        out.append(sum(1 for z in zvals if lo <= z <= hi))
    return out

def gen_small(rng):
    return [
        ([], [[0, 5]]),
        ([], []),
        ([[5, 7]], [[0, 10]]),
        ([[1, 2], [3, 4]], [[0, 10]]),
        ([[0, 0], [0, 0]], [[0, 0]]),
        ([[5, 5], [5, 5]], [[0, 10]]),
        ([[1, 2], [3, 1], [1, 1]], [[0, 3], [4, 7]]),
        ([[1, 2], [3, 1], [1, 1]], [[1, 1]]),
        ([[1, 2], [3, 1], [1, 1]], [[2, 2]]),
        ([[1, 2], [3, 1], [1, 1]], [[3, 3]]),
        ([[1, 2], [3, 1], [1, 1]], [[0, 1], [2, 2], [3, 3]]),
        ([[0, 0], [1, 1], [2, 2], [3, 3]], [[0, 3]]),
        ([[8, 9], [8, 9], [15, 0]], [[0, 15]]),
        ([[0, 1], [1, 0]], [[0, 1]]),
        ([[0, 1], [1, 0]], [[2, 3]]),
        ([[2, 3], [3, 2]], [[0, 5]]),
        ([[4, 5], [6, 7]], [[0, 15]]),
        ([[1, 4], [2, 8], [3, 12]], [[0, 15]]),
        ([[0, 0], [0, 0], [0, 0]], [[0, 0]]),
        ([[7, 8], [9, 10]], [[0, 15], [0, 0]]),
        ([[1, 2], [3, 4], [5, 6]], [[0, 10], [0, 0]]),
        ([[0, 0], [1, 0], [0, 1], [1, 1]], [[0, 1]]),
        ([[0, 0], [0, 0]], [[0, 0], [1, 1]]),
        ([[2, 2], [2, 2], [2, 2]], [[0, 0]]),
        ([[0, 0], [1, 1]], [[0, 0], [1, 1]]),
    ]

def gen_large(rng):
    limit = (1 << 20) - 1
    cases = []
    for _ in range(3):
        n = 4000
        m = 80
        points = [[rng.randint(0, limit), rng.randint(0, limit)] for _ in range(n)]
        intervals = []
        for _ in range(m):
            a = rng.randint(0, limit)
            b = rng.randint(0, limit)
            lo, hi = (a, b) if a <= b else (b, a)
            intervals.append([lo, hi])
        cases.append((points, intervals))
    return cases
