SPEC = '''
weighted_kth_stabbing_under_dynamic_order(intervals, weights, updates, k)

You are given n weighted intervals on an integer line. intervals[i] = [l_i, r_i], inclusive. weights[i] is a positive integer. updates is a list of [a, b, delta] range updates: add delta to the weight of every candidate point p with a <= p <= b. Candidate points are the distinct endpoints of the intervals. The piercing count of p is the number of intervals containing p. The base weight of p is the sum of weights of intervals containing p. The final weight of p is base weight plus the sum of deltas of updates whose [a, b] contains p. A point qualifies iff its piercing count is at least n / 2. Return the kth smallest final weight among qualifying points, using 1-based indexing. If fewer than k points qualify, return None. k is a positive integer. Final weights may be negative.

Limits: 0 <= n <= 20000, 0 <= m <= 20000, 0 <= l_i <= r_i <= 10^9, 1 <= weights[i] <= 10^9, 0 <= a <= b <= 10^9, -10^9 <= delta <= 10^9, 1 <= k <= 100000. All coordinates, weights, and deltas are integers. The solution must handle the largest sizes in about one second.

Worked example: intervals=[[1,4],[2,3],[3,5]], weights=[10,20,30], updates=[[2,4,5]], k=1. Candidate points are {1,2,3,4,5}. Counts are p=1:1, p=2:2, p=3:3, p=4:2, p=5:1. Since n/2 = 1.5, qualifying points are 2,3,4. Base weights are p=2:30, p=3:60, p=4:40. The update [2,4,5] adds 5 to p=2,3,4. Final weights are p=2:35, p=3:65, p=4:45. Sorted: [35,45,65]. For k=1 return 35.
'''

ENTRY = "weighted_kth_stabbing_under_dynamic_order"

def brute(intervals, weights, updates, k):
    n = len(intervals)
    pts = sorted({x for iv in intervals for x in (iv[0], iv[1])})
    half = n / 2
    values = []
    for p in pts:
        count = 0
        base = 0
        for iv, w in zip(intervals, weights):
            if iv[0] <= p <= iv[1]:
                count += 1
                base += w
        if count >= half:
            add = 0
            for upd in updates:
                a, b, delta = upd
                if a <= p <= b:
                    add += delta
            values.append(base + add)
    values.sort()
    if k <= len(values):
        return values[k - 1]
    return None

def gen_small(rng):
    cases = [
        ([], [], [], 1),
        ([[5, 5]], [7], [], 1),
        ([[1, 10]], [5], [(1, 10, 3)], 1),
        ([[1, 2], [2, 3]], [1, 2], [], 2),
        ([[1, 2], [1, 2]], [5, 5], [], 2),
        ([[10 ** 9, 10 ** 9 + 5]], [10 ** 9], [(0, 10 ** 9 + 5, -10 ** 9)], 1),
        ([[0, 10], [2, 8], [4, 6]], [1, 2, 3], [(2, 8, 10)], 1),
        ([[0, 10], [2, 8], [4, 6]], [1, 2, 3], [(2, 8, 10)], 3),
        ([[1, 100], [50, 150]], [9, 9], [(50, 100, 1000)], 1),
        ([[1, 3], [2, 4], [3, 5], [4, 6]], [1, 1, 1, 1], [], 2),
        ([[1, 2], [1, 2], [1, 2]], [4, 4, 4], [(1, 2, 1)], 2),
        ([[0, 0], [0, 0]], [2, 3], [], 1),
        ([[3, 7]], [10], [(4, 6, 100)], 1),
        ([[3, 7]], [10], [(3, 7, 100)], 1),
        ([[1, 5], [2, 4]], [8, 8], [(1, 5, -3)], 1),
        ([[1, 5], [2, 4]], [8, 8], [(1, 5, -3)], 2),
        ([[1, 4], [2, 3], [3, 5]], [10, 20, 30], [(2, 4, 5)], 1),
        ([[1, 4], [2, 3], [3, 5]], [10, 20, 30], [(2, 4, 5)], 4),
    ]
    while len(cases) < 28:
        n = rng.randint(0, 4)
        intervals = []
        weights = []
        for _ in range(n):
            l = rng.randint(0, 6)
            r = l + rng.randint(0, 4)
            intervals.append([l, r])
            weights.append(rng.randint(1, 20))
        m = rng.randint(0, 3)
        updates = []
        for _ in range(m):
            a = rng.randint(0, 6)
            b = a + rng.randint(0, 4)
            updates.append((a, b, rng.randint(-5, 5)))
        k = rng.randint(1, 5)
        cases.append((intervals, weights, updates, k))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 20000
        intervals = []
        weights = []
        for i in range(n):
            l = i % 10001
            r = l + 20000
            intervals.append([l, r])
            weights.append(rng.randint(1, 10 ** 9))
        m = 20000
        updates = []
        for _ in range(m):
            a = rng.randint(0, 30000)
            b = a + rng.randint(0, 5000)
            updates.append((a, b, rng.randint(-10 ** 9, 10 ** 9)))
        cases.append((intervals, weights, updates, 1))
    return cases
