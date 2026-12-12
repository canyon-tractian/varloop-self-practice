import itertools

SPEC = '''
circular_interval_minimum_depth_cover_weight(n, intervals, required, forbidden)

You are given a ring of n unit arcs, numbered 0, 1, ..., n-1 in cyclic order.
Each interval is a list [start, length, color, weight]: it covers the length consecutive arcs starting at start and wrapping around the ring, i.e. arcs start, start+1, ..., start+length-1 modulo n.
- n is an integer from 1 to 1000.
- intervals is a list of length 0 to 1000.
- start is an integer from 0 to n-1.
- length is an integer from 1 to n.
- color is an integer from 0 to 99; colors are labels and do not affect feasibility.
- weight is a positive integer from 1 to 100.
- required is a list of n integers, each 0 or 1, giving the minimum number of selected intervals that must cover each arc.
- forbidden is a list of [i, j] pairs of distinct interval indices; the two intervals at those indices may not both be selected.
- Each interval may be selected at most once.

Choose a minimum-cardinality set of intervals such that every arc a has at least required[a] selected intervals covering it, and no forbidden pair is fully selected. Among all minimum-cardinality feasible sets, return the one with minimum total weight.

Return a tuple (minimum_cardinality, minimum_weight). If no feasible set exists, return None.

Input size limits: n <= 1000, len(intervals) <= 1000, required values are 0 or 1, and forbidden has at most 100 pairs. A correct solution must handle the largest inputs in about one second.

Worked example:
circular_interval_minimum_depth_cover_weight(
    6,
    [[0, 3, 1, 5], [2, 3, 1, 4], [4, 3, 2, 6], [0, 2, 2, 1]],
    [1, 1, 1, 1, 1, 1],
    []
)
returns (3, 11).
The selected intervals are indices 3, 1, and 2: interval 3 covers arcs 0 and 1, interval 1 covers arcs 2, 3, and 4, and interval 2 covers arcs 4, 5, and 0. Together they cover every arc, and the total weight is 1 + 4 + 6 = 11.
'''

ENTRY = "circular_interval_minimum_depth_cover_weight"


def brute(n, intervals, required, forbidden):
    m = len(intervals)
    forbidden_set = set()
    for pair in forbidden:
        i, j = pair
        forbidden_set.add((i, j) if i < j else (j, i))

    for size in range(0, m + 1):
        for idxs in itertools.combinations(range(m), size):
            counts = [0] * n
            for i in idxs:
                start, length, color, weight = intervals[i]
                for offset in range(length):
                    counts[(start + offset) % n] += 1

            if any(counts[a] < required[a] for a in range(n)):
                continue

            bad = False
            for ii in range(len(idxs)):
                for jj in range(ii + 1, len(idxs)):
                    i, j = idxs[ii], idxs[jj]
                    key = (i, j) if i < j else (j, i)
                    if key in forbidden_set:
                        bad = True
                        break
                if bad:
                    break
            if bad:
                continue

            total_weight = sum(intervals[i][3] for i in idxs)
            return (size, total_weight)

    return None


def gen_small(rng):
    tuples = [
        (1, [[0, 1, 0, 1]], [1], []),
        (2, [[0, 1, 0, 5], [1, 1, 0, 7]], [1, 1], []),
        (3, [[0, 3, 0, 9]], [1, 1, 1], []),
        (3, [], [1, 1, 1], []),
        (3, [[0, 1, 0, 5]], [0, 0, 0], []),
        (2, [[0, 1, 0, 5], [1, 1, 0, 7]], [1, 1], [[0, 1]]),
        (2, [[0, 1, 0, 5], [1, 1, 0, 7], [0, 2, 0, 10]], [1, 1], [[0, 1]]),
        (2, [[0, 1, 0, 5], [1, 1, 0, 5]], [1, 1], []),
        (4, [[3, 2, 0, 4]], [1, 1, 1, 1], []),
        (4, [[0, 2, 0, 3], [2, 2, 0, 4]], [1, 1, 1, 1], []),
        (5, [[0, 3, 0, 2], [2, 3, 0, 3]], [1, 1, 1, 1, 1], []),
        (5, [[0, 2, 0, 1], [2, 2, 0, 1], [4, 2, 0, 1]], [1, 1, 1, 1, 1], []),
        (6, [[0, 3, 1, 5], [2, 3, 1, 4], [4, 3, 2, 6], [0, 2, 2, 1]], [1, 1, 1, 1, 1, 1], []),
        (3, [[0, 3, 0, 5]], [0, 1, 0], []),
        (2, [[0, 1, 0, 5], [0, 1, 0, 7], [1, 1, 0, 8]], [1, 1], []),
        (4, [[0, 4, 0, 2]], [1, 1, 1, 1], []),
        (5, [[1, 3, 0, 4], [3, 3, 0, 5]], [1, 1, 1, 1, 1], []),
        (6, [[0, 2, 0, 1], [2, 2, 0, 1], [4, 2, 0, 1]], [1, 1, 1, 1, 1, 1], []),
        (6, [[0, 2, 0, 1], [2, 2, 0, 1], [4, 2, 0, 1]], [1, 0, 1, 0, 1, 0], []),
        (5, [[0, 2, 0, 1], [2, 2, 0, 1], [4, 2, 0, 1]], [1, 1, 1, 1, 1], [[0, 2]]),
        (4, [[0, 3, 0, 2], [1, 3, 0, 3]], [1, 1, 1, 1], []),
        (4, [[0, 2, 0, 1], [2, 2, 0, 1], [0, 2, 0, 9]], [1, 1, 1, 1], []),
        (3, [[0, 2, 0, 1], [1, 2, 0, 2], [2, 2, 0, 3]], [1, 1, 1], []),
        (2, [[0, 2, 0, 1], [0, 1, 0, 100], [1, 1, 0, 100]], [1, 1], []),
        (6, [[0, 6, 0, 7]], [1, 1, 1, 1, 1, 1], []),
    ]

    while len(tuples) < 30:
        n = rng.randint(1, 5)
        m = rng.randint(0, 4)
        intervals = []
        for _ in range(m):
            start = rng.randint(0, n - 1)
            length = rng.randint(1, n)
            color = rng.randint(0, 2)
            weight = rng.randint(1, 10)
            intervals.append([start, length, color, weight])
        required = [rng.randint(0, 1) for _ in range(n)]
        forbidden = []
        for i in range(m):
            for j in range(i + 1, m):
                if rng.random() < 0.15:
                    forbidden.append([i, j])
        tuples.append((n, intervals, required, forbidden))

    return tuples


def gen_large(rng):
    large = []
    for k in (3, 5, 7):
        n = 1000
        intervals = [[s, k, s % 7, (s % 10) + 1] for s in range(n)]
        required = [1] * n
        forbidden = []
        large.append((n, intervals, required, forbidden))
    return large
