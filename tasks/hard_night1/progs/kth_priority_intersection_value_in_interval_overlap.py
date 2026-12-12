import random

SPEC = '''
kth_priority_intersection_value_in_interval_overlap(intervals, query, k)

You are given a list `intervals` of `n` half-open intervals `[left, right)` with a positive integer weight. Each interval is represented as `[left, right, weight]`. `query` is an integer point. `k` is a positive integer.

An interval covers `query` iff `left <= query < right`. Two half-open intervals `[l1, r1)` and `[l2, r2)` intersect iff `l2 < r1 and l1 < r2`; touching endpoints do not intersect.

For every interval `i` that covers `query`, define its priority as the sum of the weights of all intervals `j` that do NOT cover `query` and DO intersect interval `i`.

Return the `k`th order statistic, counting from 1, of the priorities of all intervals that cover `query`: the `k`th smallest priority. If `k` is not a positive integer, or there are fewer than `k` intervals covering `query`, return `None`. Otherwise return an integer.

Input size limits: `n <= 20000`, coordinates are integers in `[-10^9, 10^9]`, weights are integers in `[1, 10^9]`, and `k <= n`. The solution must handle the largest sizes in about one second.

Worked example:
intervals = [[0, 10, 5], [2, 5, 7], [8, 20, 9], [20, 30, 4]]
query = 5
k = 1
Only [0, 10, 5] covers query. It intersects [2, 5, 7] and [8, 20, 9], but not [20, 30, 4]. Its priority is 7 + 9 = 16. Return 16.
'''

ENTRY = "kth_priority_intersection_value_in_interval_overlap"

def brute(intervals, query, k):
    covering = []
    for i, interval in enumerate(intervals):
        l, r, w = interval
        if l <= query < r:
            covering.append(i)

    if not isinstance(k, int) or isinstance(k, bool) or k < 1 or k > len(covering):
        return None

    priorities = []
    for i in covering:
        l, r, w = intervals[i]
        total = 0
        for j, other in enumerate(intervals):
            l2, r2, w2 = other
            if l2 <= query < r2:
                continue
            if l2 < r and l < r2:
                total += w2
        priorities.append(total)

    priorities.sort()
    return priorities[k - 1]

def gen_small(rng):
    return [
        ([], 0, 1),
        ([[0, 10, 5]], 5, 1),
        ([[0, 10, 5]], 10, 1),
        ([[0, 10, 5], [0, 10, 7]], 5, 2),
        ([[0, 10, 5], [2, 5, 7]], 5, 1),
        ([[0, 10, 5], [2, 5, 7]], 5, 2),
        ([[3, 10, 5], [2, 5, 7]], 5, 1),
        ([[3, 10, 5], [0, 3, 9]], 5, 1),
        ([[0, 10, 5], [8, 20, 9]], 5, 1),
        ([[0, 10, 5], [10, 20, 9]], 5, 1),
        ([[0, 10, 5], [-5, 0, 4]], 5, 1),
        ([[0, 10, 5], [-5, 6, 4]], 5, 1),
        ([[0, 10, 5], [5, 20, 4]], 5, 1),
        ([[0, 10, 5], [6, 20, 4], [7, 8, 3]], 5, 1),
        ([[0, 10, 5], [-100, -1, 2], [11, 20, 3]], 5, 1),
        ([[0, 10, 5], [0, 10, 6], [2, 5, 7]], 5, 2),
        ([[0, 10, 5]], 5, 0),
        ([[0, 10, 5]], 5, 2),
        ([[0, 10, 10**9], [2, 5, 10**9]], 5, 1),
        ([[0, 10, 5], [0, 10, 5], [2, 5, 7]], 5, 2),
        ([[5, 10, 5], [0, 5, 9]], 5, 1),
        ([[0, 5, 5], [5, 10, 9]], 5, 1),
        ([[0, 10, 5], [9, 11, 4]], 5, 1),
        ([[0, 10, 5], [4, 6, 4]], 5, 1),
        ([[5, 10, 5], [0, 5, 9]], 5, 1),
        ([[0, 10, 5], [5, 20, 4]], 5, 1),
        ([[5, 10, 5], [0, 5, 9]], 5, 1),
        ([[0, 10, 5], [10, 20, 9]], 5, 1),
        ([[0, 10, 5], [1, 2, 3], [4, 6, 4], [2, 5, 7]], 5, 1),
        ([[0, 10, 5], [8, 9, 3], [9, 20, 4], [11, 20, 5]], 5, 1),
    ]

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 20000
        intervals = []
        for _ in range(n):
            u = rng.random()
            if u < 0.30:
                l = rng.randint(-1000, -1)
                r = rng.randint(1, 1000)
            elif u < 0.65:
                r = rng.randint(-1000, 0)
                l = rng.randint(-2000, r - 1)
            else:
                l = rng.randint(1, 1000)
                r = l + rng.randint(1, 1000)
            w = rng.randint(1, 10**9)
            intervals.append([l, r, w])
        query = 0
        count = sum(1 for l, r, w in intervals if l <= query < r)
        k = rng.randint(1, count)
        cases.append((intervals, query, k))
    return cases
