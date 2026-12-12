SPEC = '''
merged_interval_covered_length(intervals)

You are given a list of intervals. Each interval is a two-element list [start, end] of integers with start <= end. The measure of [start, end] is end - start. Intervals may be given in any order and may overlap, contain one another, touch, or have zero length.

Merge all overlapping or touching intervals and return the total measure of the union of all intervals as an integer. Touching intervals do not add extra measure beyond their union; for example, [1, 2] and [2, 3] together contribute 2.

Input size limits:
- 0 <= len(intervals) <= 200000.
- All endpoints are integers with absolute value at most 1000000000.
- For every interval, start <= end.
- The solution must handle the largest inputs in about one second.

Worked example:
intervals = [[1, 4], [2, 3], [5, 7]]
The merged intervals are [1, 4] and [5, 7], so the return value is 3 + 2 = 5.
'''

ENTRY = "merged_interval_covered_length"

def brute(intervals):
    merged = []
    for iv in intervals:
        l, r = iv
        changed = True
        while changed:
            changed = False
            for i in range(len(merged)):
                if merged[i][1] >= l and merged[i][0] <= r:
                    l = min(l, merged[i][0])
                    r = max(r, merged[i][1])
                    merged.pop(i)
                    changed = True
                    break
        merged.append([l, r])
    return sum(r - l for l, r in merged)

def gen_small(rng):
    return [
        ([],),
        ([[5, 9]],),
        ([[3, 3]],),
        ([[1, 2], [4, 5]],),
        ([[1, 4], [2, 3]],),
        ([[1, 10], [3, 5]],),
        ([[1, 2], [2, 3]],),
        ([[1, 5], [2, 3], [4, 6]],),
        ([[2, 4], [2, 4]],),
        ([[10, 20], [1, 5]],),
        ([[0, 1], [100, 101]],),
        ([[-5, -2], [-3, 0]],),
        ([[-5, -3], [-3, -1]],),
        ([[2, 2], [2, 5]],),
        ([[2, 2], [2, 2]],),
        ([[1, 2], [2, 2], [2, 3]],),
        ([[0, 1], [1, 2], [2, 3], [3, 4]],),
        ([[0, 10], [1, 2], [2, 3], [3, 4], [4, 5]],),
        ([[1, 5], [5, 9]],),
        ([[1, 2], [2, 3], [3, 4], [4, 5], [5, 6]],),
        ([[-1000000000, -999999999], [1000000000, 1000000000]],),
        ([[-1000000000, 1000000000]],),
        ([[1, 2], [1, 3], [2, 3]],),
        ([[0, 100], [50, 150], [75, 125]],),
        ([[10, 20], [0, 10]],),
        ([[-100, -50], [-75, -25]],),
        ([[5, 5], [5, 10], [0, 5]],),
        ([[1, 100], [50, 60], [55, 70]],),
        ([[0, 0], [0, 0], [0, 1]],),
        ([[-1, 1], [0, 2], [1, 3]],),
    ]

def gen_large(rng):
    n = 200000
    disjoint = [[i * 2, i * 2 + 1] for i in range(n)]
    chain = [[i, i + 150000] for i in range(n)]
    random_intervals = []
    for _ in range(n):
        start = rng.randint(0, 1000000000 - 1000)
        length = rng.randint(0, 1000)
        random_intervals.append([start, start + length])
    return [(disjoint,), (chain,), (random_intervals,)]
