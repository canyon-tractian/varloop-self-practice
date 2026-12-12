import itertools

SPEC = '''
weighted_interval_clique_cover_min_weight(intervals)

You are given a list of intervals. Each interval is a tuple (start, end, weight), where start and end are integers with start < end and weight is a positive integer. Two intervals overlap iff start_i < end_j and start_j < end_i. The interval conflict graph has one vertex per interval and an edge between overlapping intervals. A clique is a set of at least two intervals that pairwise overlap.

Choose a subset S of intervals minimizing the sum of the weights of intervals in S such that every clique of size at least two contains at least one interval from S. Return the minimum total weight as an integer.

Input size limits: 0 <= len(intervals) <= 300; start and end are integers in [-1000000000, 1000000000]; weights are integers in [1, 1000000000]. The solution must handle the largest inputs in about one second.

Worked example: intervals = [(0, 10, 4), (5, 15, 2), (20, 30, 7)]. The first two intervals overlap; the third does not. The only clique of size at least two is {0, 1}, and the cheapest choice is to choose interval 1 with weight 2, so return 2.
'''

ENTRY = "weighted_interval_clique_cover_min_weight"

def brute(intervals):
    n = len(intervals)
    best = None
    for size in range(n + 1):
        for idxs in itertools.combinations(range(n), size):
            chosen = set(idxs)
            ok = True
            for i in range(n):
                if not ok:
                    break
                si, ei, _ = intervals[i]
                for j in range(i + 1, n):
                    sj, ej, _ = intervals[j]
                    if si < ej and sj < ei:
                        if i not in chosen and j not in chosen:
                            ok = False
                            break
            if ok:
                total = sum(intervals[i][2] for i in idxs)
                if best is None or total < best:
                    best = total
    return 0 if best is None else best

def gen_small(rng):
    cases = [
        [],
        [(0, 10, 5)],
        [(0, 10, 1), (20, 30, 1)],
        [(0, 10, 5), (5, 15, 7)],
        [(0, 10, 3), (5, 15, 3)],
        [(0, 10, 1), (1, 11, 2), (2, 12, 3)],
        [(0, 10, 5), (5, 15, 1), (10, 20, 5)],
        [(10 ** 9, 10 ** 9 + 5, 100), (10 ** 9 + 2, 10 ** 9 + 7, 50)],
        [(0, 100, 1), (1, 2, 100), (2, 3, 100), (3, 4, 100)],
        [(0, 10, 9), (1, 11, 9), (2, 12, 9), (3, 13, 9)],
    ]
    for _ in range(18):
        n = rng.randint(0, 5)
        intervals = []
        for _ in range(n):
            start = rng.randint(0, 20)
            end = start + rng.randint(1, 10)
            weight = rng.randint(1, 5)
            intervals.append((start, end, weight))
        cases.append(intervals)
    return [(intervals,) for intervals in cases]

def gen_large(rng):
    cases = []
    for _ in range(3):
        intervals = []
        for _ in range(300):
            start = rng.randint(0, 1000)
            end = start + rng.randint(1, 50)
            weight = rng.randint(1, 1000000)
            intervals.append((start, end, weight))
        cases.append(intervals)
    return [(intervals,) for intervals in cases]
