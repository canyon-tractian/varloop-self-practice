SPEC = '''
interval_packing_with_slot_conflicts(intervals)

You are given a list of half-open integer intervals. Each interval is a list [start, end] with 0 <= start < end <= 10**9. Two intervals overlap iff start_i < end_j and start_j < end_i.

Choose k slots numbered 1 through k and assign every interval to exactly one slot. The assignment is valid iff:
1. Intervals assigned to the same slot do not overlap.
2. If two intervals overlap, their slot numbers do not differ by 1.

Return the minimum k for which a valid assignment exists.

Input size limits: len(intervals) is at most 500. The solution must handle the largest sizes in about a second.

Worked example:
intervals = [[0, 10], [1, 2], [3, 4], [5, 6]]
The intervals [1, 2], [3, 4], and [5, 6] are disjoint and can all use slot 1. The interval [0, 10] overlaps all three, so it cannot use slot 2; it can use slot 3. Slots 1 and 2 are adjacent, so [0, 10] and [1, 2] cannot both be packed with k = 2. Therefore the answer is 3.
'''

ENTRY = "interval_packing_with_slot_conflicts"


def brute(intervals):
    n = len(intervals)
    if n == 0:
        return 0

    overlap = [[False for _ in range(n)] for _ in range(n)]
    for i in range(n):
        si, ei = intervals[i]
        for j in range(n):
            if i == j:
                continue
            sj, ej = intervals[j]
            overlap[i][j] = si < ej and sj < ei

    for k in range(1, 2 * n):
        for assign in itertools.product(range(1, k + 1), repeat=n):
            ok = True
            for i in range(n):
                for j in range(i + 1, n):
                    if overlap[i][j]:
                        if assign[i] == assign[j]:
                            ok = False
                            break
                        if abs(assign[i] - assign[j]) == 1:
                            ok = False
                            break
                if not ok:
                    break
            if ok:
                return k
    return None


def gen_small(rng):
    cases = [
        [],
        [[0, 1]],
        [[0, 1], [2, 3]],
        [[0, 2], [1, 3]],
        [[0, 10], [1, 2], [3, 4], [5, 6]],
        [[0, 5], [0, 5]],
        [[0, 5], [0, 5], [0, 5]],
        [[0, 10**9], [1, 2]],
        [[0, 10**9], [0, 10**9], [0, 10**9], [0, 10**9]],
        [[0, 10], [2, 3], [4, 5], [6, 7], [8, 9]],
        [[0, 100], [1, 2], [2, 3], [3, 4]],
        [[5, 6], [1, 2], [9, 10], [3, 4]],
    ]
    while len(cases) < 30:
        n = rng.randint(0, 5)
        intervals = []
        for _ in range(n):
            s = rng.randint(0, 4)
            e = s + rng.randint(1, 3)
            intervals.append([s, e])
        cases.append(intervals)
    return [(intervals,) for intervals in cases]


def gen_large(rng):
    all_identical = [[0, 10**9] for _ in range(500)]
    disjoint = [[i, i + 1] for i in range(500)]
    nested = [[i, 1000 - i] for i in range(500)]
    return [(all_identical,), (disjoint,), (nested,)]
