SPEC = '''
interval_stabbing_max_points(intervals)

You are given a list `intervals` of closed integer intervals. Each interval is a list `[l, r]` with integers `0 <= l <= r <= 5000`. The list may be empty. For an integer point `x`, the load at `x` is the number of intervals whose closed range contains `x`.

Return a tuple `(max_load, points)`:
- `max_load` is the maximum load over all integer points `x` in `[min(l), max(r)]`.
- `points` is the sorted list of all integer `x` in `[min(l), max(r)]` whose load equals `max_load`.
- If `intervals` is empty, return `(0, [])`.

Rules:
- Intervals are closed: both endpoints count as contained.
- `points` must be sorted ascending.
- Return only plain Python literals: ints, bools, strings, lists, tuples, dicts, None.
- Input size limits: at most 200000 intervals; endpoints are integers from 0 to 5000 inclusive. A correct solution must handle the largest sizes in about a second.

Worked example:
intervals = [[1, 4], [2, 5], [3, 3]]
Loads: x=1 -> 1, x=2 -> 2, x=3 -> 3, x=4 -> 2, x=5 -> 1.
Return (3, [3]).
'''

ENTRY = "interval_stabbing_max_points"

def brute(intervals):
    if not intervals:
        return (0, [])
    lo = min(interval[0] for interval in intervals)
    hi = max(interval[1] for interval in intervals)
    loads = []
    for x in range(lo, hi + 1):
        count = 0
        for interval in intervals:
            l, r = interval[0], interval[1]
            if l <= x <= r:
                count += 1
        loads.append(count)
    max_load = max(loads)
    points = [x for x, load in zip(range(lo, hi + 1), loads) if load == max_load]
    return (max_load, points)

def gen_small(rng):
    return [
        ([],),
        ([[3, 3]],),
        ([[2, 5]],),
        ([[0, 0]],),
        ([[10, 10]],),
        ([[0, 10]],),
        ([[1, 4], [1, 4]],),
        ([[1, 4], [2, 3]],),
        ([[1, 2], [3, 4]],),
        ([[1, 4], [2, 5]],),
        ([[1, 3], [2, 4], [3, 5]],),
        ([[1, 4], [1, 4], [2, 3]],),
        ([[1, 2], [2, 3], [3, 4]],),
        ([[1, 3], [2, 4], [3, 5], [4, 6]],),
        ([[1, 5], [1, 5], [2, 4], [2, 4]],),
        ([[0, 2], [1, 3], [2, 4], [3, 5]],),
        ([[1, 6], [2, 5], [3, 4]],),
        ([[1, 4], [3, 6], [5, 7]],),
        ([[1, 2], [1, 2], [3, 4], [3, 4]],),
        ([[2, 2], [2, 2], [2, 2]],),
        ([[1, 1], [1, 1], [2, 2]],),
        ([[1, 3], [2, 2], [3, 3]],),
        ([[1, 4], [1, 4], [1, 4], [2, 3]],),
        ([[1, 5], [1, 5], [1, 5], [2, 4], [2, 4]],),
        ([[0, 1], [1, 2], [2, 3], [3, 4]],),
        ([[1, 2], [2, 3], [3, 4], [4, 5]],),
        ([[1, 3], [2, 4], [3, 5], [4, 6]],),
        ([[1, 2], [2, 3], [1, 3]],),
        ([[1, 4], [2, 3], [3, 4], [2, 4]],),
        ([[1, 2], [2, 3], [3, 4], [4, 5], [5, 6]],),
    ]

def gen_large(rng):
    results = []
    for _ in range(3):
        intervals = []
        for _ in range(200000):
            l = rng.randint(0, 5000)
            r = rng.randint(l, 5000)
            intervals.append([l, r])
        results.append((intervals,))
    return results
