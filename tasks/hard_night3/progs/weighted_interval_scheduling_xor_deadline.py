SPEC = '''
weighted_interval_scheduling_xor_deadline(intervals, target_xor)

You are given a list of intervals. Each interval is a tuple (start, end, weight, deadline, label), where start and end are integers with 0 <= start < end, weight is an integer from 0 to 10^9, deadline is an integer from 0 to 10^9, and label is 0 or 1.

Choose a subset of intervals that is non-overlapping: for any two chosen intervals, one ends at or before the other starts. Every chosen interval must satisfy end <= deadline. The xor of the labels of the chosen intervals must equal target_xor, where target_xor is 0 or 1. Maximize the sum of weights.

Return the maximum total weight as an integer. Return -1 if no subset satisfies all constraints. The empty subset is allowed and has xor 0.

Input size limits: len(intervals) <= 3000; all coordinates, deadlines, and weights are integers within the stated ranges. The largest tests must be solved in about one second.

Worked example: intervals = [(0, 10, 5, 10, 0), (5, 15, 7, 15, 1), (10, 20, 6, 20, 1)], target_xor = 1. The best choice is the first and third intervals, weight 5 + 6 = 11, labels 0 xor 1 = 1. Return 11.
'''

ENTRY = "weighted_interval_scheduling_xor_deadline"

def brute(intervals, target_xor):
    n = len(intervals)
    best = None
    for mask in range(1 << n):
        chosen = []
        for i in range(n):
            if (mask >> i) & 1:
                chosen.append(intervals[i])
        ok = True
        xor_label = 0
        total = 0
        for start, end, weight, deadline, label in chosen:
            if end > deadline:
                ok = False
                break
            xor_label ^= label
            total += weight
        if ok:
            ordered = sorted(chosen, key=lambda x: (x[0], x[1]))
            for i in range(1, len(ordered)):
                if ordered[i][0] < ordered[i - 1][1]:
                    ok = False
                    break
        if not ok:
            continue
        if xor_label != target_xor:
            continue
        if best is None or total > best:
            best = total
    if best is None:
        if target_xor == 0:
            return 0
        return -1
    return best

def gen_small(rng):
    cases = [
        ([], 0),
        ([], 1),
        ([(0, 10, 5, 10, 0)], 0),
        ([(0, 10, 5, 10, 1)], 1),
        ([(0, 10, 5, 10, 1)], 0),
        ([(0, 10, 5, 9, 1)], 1),
        ([(0, 10, 3, 10, 0), (10, 20, 4, 20, 0)], 0),
        ([(0, 10, 5, 10, 0), (5, 15, 6, 15, 0)], 0),
        ([(0, 10, 1, 10, 0), (10, 20, 2, 20, 0), (20, 30, 3, 30, 0)], 0),
        ([(0, 10, 5, 10, 0), (10, 20, 5, 20, 0)], 0),
        ([(0, 10, 0, 10, 0), (10, 20, 0, 20, 0)], 0),
        ([(0, 10, 7, 10, 1)], 1),
        ([(0, 10, 7, 9, 1)], 1),
        ([(0, 10, 4, 10, 1), (10, 20, 4, 20, 1)], 0),
        ([(0, 10, 4, 10, 1), (10, 20, 4, 20, 1)], 1),
        ([(0, 10, 9, 10, 0), (5, 15, 8, 15, 1)], 1),
        ([(0, 10, 9, 10, 1), (10, 20, 8, 20, 1)], 0),
        ([(0, 10, 9, 10, 1), (10, 20, 8, 20, 1)], 1),
        ([(0, 10, 1, 10, 0), (5, 15, 2, 15, 1), (10, 20, 3, 20, 1)], 1),
        ([(0, 10, 100, 10, 0), (0, 10, 99, 10, 1)], 1),
    ]
    for _ in range(15):
        n = rng.randint(0, 7)
        intervals = []
        for _ in range(n):
            start = rng.randint(0, 5)
            length = rng.randint(1, 4)
            end = start + length
            weight = rng.randint(0, 10)
            deadline = end + rng.randint(-1, 3)
            label = rng.randint(0, 1)
            intervals.append((start, end, weight, deadline, label))
        cases.append((intervals, rng.randint(0, 1)))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 3000
        intervals = []
        for i in range(n):
            start = rng.randint(0, 10**9 - 1000)
            length = rng.randint(1, 1000)
            end = start + length
            weight = rng.randint(0, 10**9)
            if i == 0:
                label = 1
                deadline = end
            else:
                label = rng.randint(0, 1)
                deadline = end + rng.randint(0, 10**9 - end)
            intervals.append((start, end, weight, deadline, label))
        cases.append((intervals, rng.randint(0, 1)))
    return cases
