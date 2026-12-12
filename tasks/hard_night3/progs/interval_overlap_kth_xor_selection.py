SPEC = """
interval_overlap_kth_xor_selection(intervals, budget, k)

Given a list `intervals` of tuples `(left, right, weight, xor_label)`, where `left <= right`, `weight` is a positive integer, and `xor_label` is an integer from 0 to 255, consider every nonempty subset of intervals whose total weight is at most `budget`.

A subset is overlapping iff every pair of intervals in it overlaps, equivalently `max(left) <= min(right)`. A class is a nonempty overlapping subset whose total weight is at most `budget`. For each class, compute the xor of the `xor_label` values of its intervals.

Return the k-th smallest distinct xor value among all classes. If there are fewer than k distinct xor values, return -1.

Input limits: at most 60 intervals, weights from 1 to 10, budget from 0 to 40, xor_label from 0 to 255, and k from 1 to 256. The solution must handle the largest sizes in about a second.

Worked example:
intervals = [(0, 10, 1, 5), (0, 10, 1, 3), (20, 30, 1, 9)]
budget = 2
k = 2

The distinct class xors are {5, 3, 9, 6}; the second smallest is 5, so the function returns 5.
"""

ENTRY = "interval_overlap_kth_xor_selection"


def brute(intervals, budget, k):
    n = len(intervals)
    values = set()
    for mask in range(1, 1 << n):
        total = 0
        xor_value = 0
        max_left = None
        min_right = None
        ok = True
        for i in range(n):
            if not ((mask >> i) & 1):
                continue
            left, right, weight, xor_label = intervals[i]
            total += weight
            if total > budget:
                ok = False
                break
            xor_value ^= xor_label
            if max_left is None or left > max_left:
                max_left = left
            if min_right is None or right < min_right:
                min_right = right
        if ok and max_left is not None and max_left <= min_right:
            values.add(xor_value)
    if len(values) < k:
        return -1
    return sorted(values)[k - 1]


def gen_small(rng):
    cases = [
        ([], 0, 1),
        ([], 10, 1),
        ([(0, 10, 1, 5)], 0, 1),
        ([(0, 10, 1, 5)], 1, 1),
        ([(0, 10, 1, 5)], 1, 2),
        ([(0, 10, 1, 0), (0, 10, 1, 0)], 2, 1),
        ([(0, 10, 1, 255), (0, 10, 1, 255)], 2, 1),
        ([(0, 10, 1, 7), (5, 15, 1, 7)], 2, 1),
        ([(0, 5, 1, 7), (10, 15, 1, 7)], 2, 1),
        ([(0, 10, 5, 3), (0, 10, 5, 4)], 10, 1),
        ([(0, 10, 6, 3), (0, 10, 6, 4)], 10, 1),
        ([(0, 10, 1, 1), (0, 10, 1, 2), (0, 10, 1, 4)], 3, 4),
        ([(0, 10, 1, 1), (0, 10, 1, 2), (0, 10, 1, 4)], 2, 3),
        ([(0, 10, 2, 9), (0, 10, 2, 9)], 4, 1),
        ([(0, 10, 1, 255), (0, 10, 1, 0)], 2, 2),
    ]
    for _ in range(20):
        n = rng.randint(0, 4)
        intervals = []
        for _ in range(n):
            left = rng.randint(0, 5)
            right = left + rng.randint(0, 5)
            weight = rng.randint(1, 3)
            xor_label = rng.randint(0, 15)
            intervals.append((left, right, weight, xor_label))
        budget = rng.randint(0, 6)
        k = rng.randint(1, 8)
        cases.append((intervals, budget, k))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        intervals = []
        for _ in range(60):
            left = rng.randint(0, 20)
            right = left + rng.randint(0, 20)
            weight = rng.randint(1, 10)
            xor_label = rng.randint(0, 255)
            intervals.append((left, right, weight, xor_label))
        budget = 40
        k = rng.randint(1, 256)
        cases.append((intervals, budget, k))
    return cases
