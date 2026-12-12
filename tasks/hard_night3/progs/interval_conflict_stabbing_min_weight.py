SPEC = '''
Task: interval_conflict_stabbing_min_weight(intervals, required, forbidden)

You are given n candidate intervals. Each interval is a list [left, right, weight] with integers left <= right and positive integer weight. An integer point p is covered by an interval iff left <= p <= right.

required is a list of distinct integer points that must be covered by at least one chosen interval.
forbidden is a list of intervals [a, b] with integers a <= b. The constraint is: for every forbidden interval [a, b], no integer point x with a <= x <= b may be covered by two or more chosen intervals.

Choose a subset S of candidate intervals minimizing the sum of weights. The chosen intervals must cover every point in required and satisfy the forbidden constraint. Return the minimum total weight as an integer. Return None if no subset can satisfy the constraints.

Input limits: 0 <= n <= 40; 0 <= len(required) <= 30; 0 <= len(forbidden) <= 10; coordinates are integers from 0 to 10^9 and weights are integers from 1 to 10^9. The solution must handle the largest sizes in about one second.

Worked example: intervals=[[0,10,5],[0,5,1],[4,9,2],[6,10,3]], required=[2,7], forbidden=[[4,6]]. The minimum is 4: choose intervals [0,5,1] and [6,10,3]. They cover 2 and 7; within forbidden [4,6], the first covers 4 and 5 and the second covers 6, so no integer point is covered by both. Return 4.
'''

ENTRY = "interval_conflict_stabbing_min_weight"

def brute(intervals, required, forbidden):
    n = len(intervals)
    req = list(required)
    best = None
    for mask in range(1 << n):
        sel = [intervals[i] for i in range(n) if (mask >> i) & 1]
        ok = True
        for p in req:
            if not any(l <= p <= r for l, r, w in sel):
                ok = False
                break
        if not ok:
            continue
        ok = True
        for a, b in forbidden:
            for i in range(len(sel)):
                l1, r1, _ = sel[i]
                for j in range(i + 1, len(sel)):
                    l2, r2, _ = sel[j]
                    if max(l1, l2, a) <= min(r1, r2, b):
                        ok = False
                        break
                if not ok:
                    break
            if not ok:
                break
        if not ok:
            continue
        cost = sum(w for l, r, w in sel)
        if best is None or cost < best:
            best = cost
    return best

def gen_small(rng):
    tuples = [
        ([], [], []),
        ([], [1], []),
        ([[0, 10, 5]], [5], []),
        ([[0, 10, 5]], [20], []),
        ([[0, 10, 5]], [0, 10], []),
        ([[0, 10, 5], [0, 10, 5]], [5], []),
        ([[0, 10, 5], [0, 10, 7]], [5], []),
        ([[0, 5, 1], [4, 9, 2], [6, 10, 3]], [2, 7], [[4, 6]]),
        ([[0, 5, 1], [4, 9, 2]], [2, 7], [[4, 6]]),
        ([[0, 10, 1], [5, 15, 1]], [7], [[5, 10]]),
        ([[0, 10, 1], [5, 15, 2]], [7], [[5, 10]]),
        ([[0, 10, 1], [5, 15, 1]], [7, 12], [[5, 10]]),
        ([[0, 10, 1], [5, 15, 2]], [7, 12], [[5, 10]]),
        ([[0, 10, 1], [5, 15, 1]], [7, 12], [[6, 8]]),
    ]
    while len(tuples) < 25:
        n = rng.randint(0, 4)
        intervals = []
        for _ in range(n):
            l = rng.randint(0, 5)
            r = l + rng.randint(0, 3)
            w = rng.randint(1, 5)
            intervals.append([l, r, w])
        k = rng.randint(0, 3)
        req = sorted(rng.sample(range(0, 7), k))
        forb = []
        for _ in range(rng.randint(0, 2)):
            a = rng.randint(0, 5)
            b = a + rng.randint(0, 2)
            forb.append([a, b])
        tuples.append((intervals, req, forb))
    return tuples

def gen_large(rng):
    def make(offset, weight_start):
        intervals = []
        for i in range(40):
            l = offset + 10 * i
            intervals.append([l, l + 5, weight_start + i])
        required = [offset + 10 * i + 2 for i in range(30)]
        forbidden = [[offset + 1000 + i, offset + 1000 + i + 1] for i in range(10)]
        return (intervals, required, forbidden)
    return [make(0, 1), make(10000, 100), make(20000, 1000)]
