SPEC = '''
metric_slope_partition_dp(a)

Given a strictly increasing list of integers a, partition it into consecutive nonempty segments. For a segment from index i to index j inclusive, let length = j - i + 1.

Define:
- left_slope = a[i + 1] - a[i] if length >= 2, otherwise 0.
- right_slope = a[j] - a[j - 1] if length >= 2, otherwise 0.
- parity_cost = 1 if length is odd, otherwise 0.
- segment_cost = left_slope * right_slope + parity_cost.

The total cost of a partition is the sum of segment_cost over all segments. Return the minimum possible total cost.

Input limits:
- 0 <= len(a) <= 2000.
- 0 <= a[i] <= 10^9.
- a is strictly increasing.
- The solution must handle the largest inputs in about one second.

Worked example:
a = [1, 2, 4, 8]
The differences are 1, 2, 4. An optimal partition is [1, 2], [4], [8], with cost 1 + 1 + 1 = 3.
Return 3.
'''

ENTRY = "metric_slope_partition_dp"

def brute(a):
    n = len(a)
    if n == 0:
        return 0
    best = [None]

    def rec(i, total):
        if i == n:
            if best[0] is None or total < best[0]:
                best[0] = total
            return
        for j in range(i, n):
            length = j - i + 1
            if length >= 2:
                left = a[i + 1] - a[i]
                right = a[j] - a[j - 1]
            else:
                left = 0
                right = 0
            cost = left * right + (1 if length % 2 == 1 else 0)
            rec(j + 1, total + cost)

    rec(0, 0)
    return best[0]

def gen_small(rng):
    cases = [
        [],
        [5],
        [1, 2],
        [1, 2, 3],
        [1, 3, 6],
        [10, 20, 30, 40],
        [1, 2, 4, 8, 16],
        [100, 101, 102, 103, 104],
        [0, 1, 2, 3, 4, 5],
        [7, 8, 9, 10, 11, 12],
        [1, 100, 101, 102, 103],
        [5, 6, 7, 8, 9, 10, 11],
        [2, 3, 5, 7, 11],
        [9, 10, 12, 15, 20],
        [4, 5, 6, 7, 8, 9],
        [3, 4, 6, 9, 13],
        [8, 9, 10, 11, 12, 13, 14],
        [2, 4, 6, 8, 10],
        [1, 5, 10, 15, 20],
        [3, 7, 11, 15, 19, 23],
    ]
    while len(cases) < 25:
        n = rng.randint(0, 6)
        if n == 0:
            a = []
        else:
            a = [0]
            for _ in range(n - 1):
                a.append(a[-1] + rng.randint(1, 5))
        cases.append(a)
    return [(a,) for a in cases]

def gen_large(rng):
    cases = []
    cases.append(list(range(2000)))

    a = [0]
    for _ in range(1999):
        a.append(a[-1] + rng.randint(1, 50))
    cases.append(a)

    a = [0]
    for _ in range(1999):
        a.append(a[-1] + rng.randint(1, 1000))
    cases.append(a)

    return [(a,) for a in cases]
