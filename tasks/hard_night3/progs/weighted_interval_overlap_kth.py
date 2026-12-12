import random

SPEC = '''
weighted_interval_overlap_kth(intervals, points, k)

Task:
- intervals is a list of (l, r, w), where l <= r and w is a nonnegative integer weight.
- points is a list of integer query points.
- For a point p, an interval covers p iff l <= p <= r.
- For each point p covered by at least one interval, compute:
  - depth(p) = number of intervals covering p,
  - weight_at_point(p) = sum of w over intervals covering p.
- For each depth d that occurs among covered points, compute layer_weight(d) = sum of weight_at_point(p) over all covered points p with depth(p) == d.
- Return the kth largest value among layer_weight(d) for occurring depths d, using 1-based k.
- If k is not a positive integer or k is larger than the number of occurring depths, return None.
- Points covered by no interval are ignored.

Limits:
- 0 <= len(intervals) <= 100000
- 0 <= len(points) <= 100000
- 0 <= l <= r <= 200000
- 0 <= w <= 1000000
- k is an integer.
- The solution must handle the largest sizes in about one second.

Worked example:
intervals = [(1, 10, 5), (3, 7, 2), (8, 9, 1)]
points = [5, 9, 20]
k = 1
For p=5: intervals 1 and 2 cover it, depth 2, weight_at_point 7.
For p=9: intervals 1 and 3 cover it, depth 2, weight_at_point 6.
For p=20: no interval covers it, ignored.
layer_weight(2) = 13.
Return 13.
'''

ENTRY = "weighted_interval_overlap_kth"

def brute(intervals, points, k):
    layer_sum = {}
    for p in points:
        depth = 0
        wsum = 0
        for l, r, w in intervals:
            if l <= p <= r:
                depth += 1
                wsum += w
        if depth == 0:
            continue
        layer_sum[depth] = layer_sum.get(depth, 0) + wsum
    values = sorted(layer_sum.values(), reverse=True)
    if not isinstance(k, int) or isinstance(k, bool) or k < 1 or k > len(values):
        return None
    return values[k - 1]

def gen_small(rng):
    return [
        ([], [1, 2], 1),
        ([], [], 1),
        ([(1, 10, 5)], [5], 1),
        ([(1, 10, 5)], [20], 1),
        ([(1, 10, 5)], [1], 1),
        ([(1, 10, 5)], [10], 1),
        ([(1, 10, 5), (3, 7, 2)], [5], 1),
        ([(1, 10, 5), (3, 7, 2)], [5], 2),
        ([(1, 10, 5), (3, 7, 2)], [5, 20], 1),
        ([(1, 10, 5), (3, 7, 2)], [5, 20], 2),
        ([(1, 10, 5), (3, 7, 2)], [5, 9], 1),
        ([(1, 10, 5), (3, 7, 2)], [5, 9], 2),
        ([(1, 10, 1000000)], [5], 1),
        ([(1, 10, 0)], [5], 1),
        ([(1, 10, 5)], [5], 0),
        ([(1, 10, 5)], [5], -1),
        ([(1, 10, 5)], [5], 2),
        ([(1, 5, 1), (5, 10, 2)], [5], 1),
        ([(1, 5, 1), (5, 10, 2)], [5], 2),
        ([(1, 10, 1), (2, 9, 2), (3, 8, 3)], [5], 1),
        ([(1, 10, 1)], [20, 30], 1),
        ([(1, 10, 4)], [5, 5, 5], 1),
        ([(1, 10, 1), (1, 10, 2)], [5], 1),
        ([(1, 10, 5), (2, 3, 1)], [2, 5], 1),
        ([(1, 10, 5), (2, 3, 1)], [2, 5], 2),
        ([(1, 10, 5), (2, 3, 1), (4, 6, 2)], [2, 5, 7], 3),
        ([(1, 10, 5), (2, 3, 1), (4, 6, 2)], [2, 5, 7], 4),
    ]

def gen_large(rng):
    out = []
    for _ in range(3):
        n = 100000
        m = 100000
        intervals = []
        for _ in range(n):
            l = rng.randint(0, 200000)
            r = l + rng.randint(0, 5000)
            w = rng.randint(1, 1000)
            intervals.append((l, r, w))
        points = [rng.randint(0, 205000) for _ in range(m)]
        out.append((intervals, points, 1))
    return out
