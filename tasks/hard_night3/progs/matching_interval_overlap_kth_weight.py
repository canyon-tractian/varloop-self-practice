SPEC = '''matching_interval_overlap_kth_weight(red, green, blue, queries)

red, green, and blue are lists of intervals. Each interval is [l, r, lw, rw], where l and r are integers with 0 <= l <= r <= 200000, and lw and rw are positive integers with 1 <= lw, rw <= 100000.

A point p is covered if at least one interval from any color satisfies l <= p <= r. For a covered point p, form the multiset M(p) containing lw and rw for every interval, from any color, satisfying l <= p <= r.

Each query is [p, k], where p is an integer and k is an integer. Return None if p is not covered, or if k < 1, or if k > len(M(p)). Otherwise return the kth smallest element of M(p), using 1-based indexing. Return a list with one result per query, in query order.

Input size limits: each of red, green, and blue has at most 4000 intervals; queries has at most 8000 entries; there are at most 12000 intervals total; coordinates are at most 200000 and weights are at most 100000. The solution must handle the largest sizes in about a second.

Worked example:
red = [[1, 10, 5, 7]]
green = [[2, 8, 3, 9]]
blue = [[5, 20, 4, 6]]
queries = [[6, 1], [6, 5], [6, 7], [11, 1]]
Output: [3, 7, None, 4]
'''

ENTRY = "matching_interval_overlap_kth_weight"

def brute(red, green, blue, queries):
    intervals = list(red) + list(green) + list(blue)
    out = []
    for q in queries:
        p, k = q
        vals = []
        for iv in intervals:
            l, r, lw, rw = iv
            if l <= p <= r:
                vals.append(lw)
                vals.append(rw)
        if not vals:
            out.append(None)
            continue
        if not isinstance(k, int) or isinstance(k, bool) or k < 1 or k > len(vals):
            out.append(None)
            continue
        vals.sort()
        out.append(vals[k - 1])
    return out

def gen_small(rng):
    cases = [
        ([], [], [], [[5, 1]]),
        ([[1, 10, 4, 6]], [], [], [[5, 1], [5, 2], [5, 3], [11, 1]]),
        ([[2, 8, 9, 1]], [], [], [[2, 1], [2, 2], [8, 1], [8, 2]]),
        ([[1, 10, 5, 5]], [[1, 10, 5, 5]], [[1, 10, 5, 5]], [[5, 1], [5, 2], [5, 3], [5, 4], [5, 5], [5, 6]]),
        ([[0, 100000, 1, 100000]], [], [], [[50000, 1], [50000, 2]]),
        ([[1, 2, 7, 8]], [], [], [[1, 0], [1, -1], [1, 3]]),
        ([[1, 2, 3, 4]], [], [], [[3, 1]]),
        ([[1, 5, 10, 20]], [[5, 9, 30, 40]], [], [[5, 2]]),
        ([[1, 10, 1, 2]], [[1, 10, 3, 4]], [[1, 10, 5, 6]], [[5, 3]]),
        ([[1, 2, 3, 4]], [], [], []),
        ([[5, 5, 7, 8]], [], [], [[5, 1], [5, 2]]),
        ([[1, 10, 5, 5]], [[1, 10, 5, 5]], [], [[5, 3]]),
        ([[1, 10, 2, 9]], [], [], [[5, 2]]),
        ([[1, 10, 2, 9]], [], [], [[5, 3]]),
        ([[1, 2, 1, 2]], [[3, 4, 3, 4]], [[5, 6, 5, 6]], [[2, 1], [3, 1], [4, 1], [6, 1], [7, 1]]),
        ([[0, 10, 100000, 1]], [[0, 10, 1, 100000]], [], [[5, 1], [5, 4]]),
        ([[1, 10, 3, 4]], [], [], [[0, 1]]),
        ([[1, 10, 3, 4]], [], [], [[11, 1]]),
        ([[0, 100000, 100000, 1]], [[0, 100000, 1, 100000]], [], [[50000, 2], [50000, 3]]),
    ]

    def make_intervals(n):
        arr = []
        for _ in range(n):
            l = rng.randint(0, 5)
            r = l + rng.randint(0, 5)
            arr.append([l, r, rng.randint(1, 20), rng.randint(1, 20)])
        return arr

    for _ in range(12):
        red = make_intervals(rng.randint(0, 2))
        green = make_intervals(rng.randint(0, 2))
        blue = make_intervals(rng.randint(0, 2))
        queries = []
        for _ in range(rng.randint(0, 4)):
            queries.append([rng.randint(0, 10), rng.randint(1, 6)])
        cases.append((red, green, blue, queries))
    return cases

def gen_large(rng):
    cases = []

    def make(n):
        arr = []
        for _ in range(n):
            l = rng.randint(0, 100000)
            r = l + rng.randint(0, 200)
            arr.append([l, r, rng.randint(1, 100000), rng.randint(1, 100000)])
        return arr

    for _ in range(3):
        red = make(4000)
        green = make(4000)
        blue = make(4000)
        queries = [[rng.randint(0, 102000), rng.randint(1, 30)] for _ in range(8000)]
        cases.append((red, green, blue, queries))
    return cases
