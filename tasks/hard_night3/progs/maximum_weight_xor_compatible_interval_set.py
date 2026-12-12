SPEC = '''
maximum_weight_xor_compatible_interval_set(intervals, weights, labels)

You are given n intervals, n integer weights, and n integer xor labels.
Each interval is half-open: [l_i, r_i). Two intervals overlap iff
l_i < r_j and l_j < r_i.

Two intervals are compatible iff:
1. they do not overlap, and
2. xor(label_i, label_j) == 0, where xor is bitwise XOR.

Return the maximum total weight of any subset of intervals whose pairwise
compatibility holds. The empty subset has weight 0.

Input limits:
- 0 <= n <= 100000
- 0 <= l_i < r_i <= 10^9
- 0 <= weights[i] <= 10^9
- 0 <= labels[i] < 2^20
- All arguments are plain Python literals.

The solution must handle the largest inputs in about one second.

Worked example:
intervals = [(1, 2), (2, 3), (1, 3)]
weights   = [10, 20, 100]
labels    = [3, 3, 3]

The first two intervals are disjoint and have the same label, so they are
compatible and together weigh 30. The third interval overlaps both, so it
cannot be added. The maximum total weight is 30.
'''

ENTRY = "maximum_weight_xor_compatible_interval_set"


def brute(intervals, weights, labels):
    best = 0
    n = len(intervals)
    for size in range(0, n + 1):
        for idxs in itertools.combinations(range(n), size):
            ok = True
            total = 0
            for a in range(len(idxs)):
                i = idxs[a]
                li, ri = intervals[i]
                for b in range(a + 1, len(idxs)):
                    j = idxs[b]
                    lj, rj = intervals[j]
                    overlaps = li < rj and lj < ri
                    if overlaps or (labels[i] ^ labels[j]) != 0:
                        ok = False
                        break
                if not ok:
                    break
            if ok:
                total = sum(weights[i] for i in idxs)
                if total > best:
                    best = total
    return best


def gen_small(rng):
    return [
        ([], [], []),
        ([(0, 1)], [5], [7]),
        ([(0, 10)], [0], [0]),
        ([(0, 1), (2, 3)], [5, 7], [4, 4]),
        ([(0, 2), (1, 3)], [5, 7], [4, 4]),
        ([(0, 1), (2, 3)], [5, 7], [4, 5]),
        ([(0, 1), (1, 2), (2, 3)], [1, 2, 3], [9, 9, 9]),
        ([(0, 2), (1, 3), (2, 4)], [5, 6, 7], [1, 1, 1]),
        ([(0, 1), (2, 3)], [5, 5], [2, 2]),
        ([(0, 2), (1, 3)], [5, 5], [2, 2]),
        ([(0, 1), (2, 3)], [100, 100], [1048575, 1048575]),
        ([(0, 1), (2, 3)], [100, 100], [0, 0]),
        ([(0, 1), (2, 3)], [9, 9], [1, 2]),
        ([(0, 2), (0, 2)], [5, 7], [3, 3]),
        ([(0, 1), (1, 2)], [3, 4], [8, 8]),
        ([(0, 10), (2, 3)], [100, 1], [5, 5]),
        ([(0, 1), (2, 3)], [100, 1], [1, 2]),
        ([(0, 1), (1, 2), (2, 3), (3, 4)], [1, 1, 1, 1], [6, 6, 6, 6]),
        ([(0, 2), (1, 3), (2, 4), (3, 5)], [10, 9, 8, 7], [0, 0, 0, 0]),
        ([(0, 5), (1, 2), (3, 4)], [50, 10, 20], [7, 7, 7]),
        ([(0, 5), (1, 2), (3, 4)], [50, 10, 20], [7, 8, 7]),
        ([(0, 2), (2, 4), (4, 6)], [3, 4, 5], [5, 5, 5]),
        ([(0, 3), (1, 2), (2, 3)], [8, 1, 2], [4, 4, 4]),
        ([(0, 2), (2, 4), (1, 3)], [5, 6, 7], [9, 9, 9]),
        ([(0, 1), (1, 2), (2, 3), (3, 4), (4, 5)], [1, 2, 3, 4, 5], [0, 0, 0, 0, 0]),
        ([(0, 1), (1, 2), (2, 3), (3, 4), (4, 5)], [5, 4, 3, 2, 1], [1, 1, 1, 1, 1]),
        ([(0, 2), (2, 4), (0, 4)], [10, 20, 100], [3, 3, 3]),
        ([(0, 2), (2, 4), (0, 4)], [10, 20, 100], [3, 3, 4]),
        ([(0, 1), (2, 3), (4, 5)], [1, 2, 3], [5, 5, 5]),
        ([(0, 1), (2, 3), (4, 5)], [1, 2, 3], [5, 5, 6]),
    ]


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 100000
        intervals = []
        weights = []
        labels = []
        for _ in range(n):
            l = rng.randint(0, 10**9 - 1000)
            r = l + rng.randint(1, 1000)
            intervals.append((l, r))
            weights.append(rng.randint(0, 10**9))
            labels.append(rng.randint(0, 2**20 - 1))
        cases.append((intervals, weights, labels))
    return cases
