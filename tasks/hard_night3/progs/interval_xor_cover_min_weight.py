SPEC = '''
interval_xor_cover_min_weight(intervals, target)

You are given a list `intervals` of intervals. Each interval is a list
`[left, right, xor, weight]`, where `left <= right`, `xor` is a nonnegative integer label,
and `weight` is a positive integer. Intervals are closed intervals: two intervals intersect
if their closed ranges overlap, including touching at an endpoint.

Choose a subset of the intervals to be "cover intervals". A chosen interval covers a target
interval if they intersect. Every interval whose `xor` equals `target` must be covered by at
least one chosen interval. Intervals whose `xor` does not equal `target` may still be chosen
as cover intervals.

Return the minimum total weight of the chosen intervals. If no interval has `xor == target`,
return `0`. The answer always exists because all intervals may be chosen.

Input size limits: `len(intervals) <= 3000`; `0 <= left <= right <= 10**9`;
`0 <= xor <= 255`; `1 <= weight <= 10**9`. A correct solution must handle the largest
inputs in about one second.

Worked example:
intervals = [
    [0, 10, 1, 5],
    [2, 4, 2, 1],
    [3, 7, 1, 3],
    [6, 9, 1, 4],
    [8, 12, 2, 2],
]
target = 1
Return 3.
'''

ENTRY = "interval_xor_cover_min_weight"


def brute(intervals, target):
    n = len(intervals)
    target_intervals = [iv for iv in intervals if iv[2] == target]
    best = 0 if not target_intervals else None

    for mask in range(0, 1 << n):
        chosen = [intervals[i] for i in range(n) if (mask >> i) & 1]
        total = sum(iv[3] for iv in chosen)
        if best is not None and total >= best:
            continue
        ok = True
        for iv in target_intervals:
            covered = False
            for cv in chosen:
                if iv[0] <= cv[1] and cv[0] <= iv[1]:
                    covered = True
                    break
            if not covered:
                ok = False
                break
        if ok:
            if best is None or total < best:
                best = total
    return best


def gen_small(rng):
    tuples = [
        ([], 0),
        ([[0, 5, 1, 7]], 1),
        ([[0, 5, 1, 7]], 2),
        ([[0, 5, 1, 7], [2, 3, 1, 2]], 1),
        ([[0, 5, 1, 7], [2, 3, 1, 2]], 2),
        ([[0, 10, 1, 5], [2, 4, 2, 1], [3, 7, 1, 3], [6, 9, 1, 4], [8, 12, 2, 2]], 1),
        ([[0, 5, 0, 1], [5, 10, 0, 1], [0, 10, 1, 9]], 0),
        ([[0, 1, 0, 5], [1, 2, 0, 5], [2, 3, 0, 5]], 0),
        ([[0, 3, 0, 2], [1, 2, 0, 2], [2, 4, 0, 2]], 0),
        ([[0, 4, 0, 1], [0, 4, 0, 1], [0, 4, 0, 1]], 0),
        ([[0, 2, 0, 3], [2, 4, 0, 3], [4, 6, 0, 3]], 0),
        ([[0, 6, 1, 1], [1, 2, 1, 100], [3, 4, 1, 100]], 1),
    ]

    while len(tuples) < 30:
        n = rng.randint(0, 5)
        intervals = []
        for _ in range(n):
            left = rng.randint(0, 5)
            right = left + rng.randint(0, 4)
            xor = rng.randint(0, 2)
            weight = rng.randint(1, 5)
            intervals.append([left, right, xor, weight])
        target = rng.randint(0, 2)
        tuples.append((intervals, target))

    return tuples


def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 2500
        intervals = []
        for _ in range(n):
            left = rng.randint(0, 20000)
            right = left + rng.randint(1, 2000)
            xor = rng.randint(0, 3)
            weight = rng.randint(1, 1000)
            intervals.append([left, right, xor, weight])
        target = rng.randint(0, 3)
        tuples.append((intervals, target))
    return tuples
