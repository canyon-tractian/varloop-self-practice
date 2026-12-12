import random

SPEC = '''
xor_labeled_interval_cover(labels, seg_cost)

Given n points on a line, indexed 0..n-1 from left to right, each point i has a nonnegative integer label labels[i]. seg_cost is an n by n matrix where seg_cost[i][j] is the cost of covering the contiguous segment i..j, inclusive, for 0 <= i <= j < n; entries with i > j are ignored.

Choose a partition of all n points into contiguous segments. Every chosen segment must have nonzero XOR of its labels, and the XOR of the labels of all covered points must be zero. Return the minimum total cost of such a partition, or None if no such partition exists.

Limits: 0 <= n <= 250. labels[i] are nonnegative integers below 2^30. seg_cost[i][j] are nonnegative integers below 10^9. The solution must handle the largest sizes in about one second.

Example:
labels = [1, 2, 3]
seg_cost = [[5, 10, 100],
            [0, 7, 20],
            [0, 0, 9]]
The valid partitions include [0],[1],[2] costing 5+7+9=21, [0,1],[2] costing 10+9=19, and [0],[1,2] costing 5+20=25. The whole segment has XOR 0 and is invalid. Return 19.
'''

ENTRY = "xor_labeled_interval_cover"

def brute(labels, seg_cost):
    n = len(labels)

    def xor_range(i, j):
        x = 0
        for k in range(i, j + 1):
            x ^= labels[k]
        return x

    total_xor = 0
    for x in labels:
        total_xor ^= x

    best = None

    def rec(start, cost):
        nonlocal best
        if start == n:
            if total_xor == 0:
                if best is None or cost < best:
                    best = cost
            return
        for end in range(start, n):
            if xor_range(start, end) == 0:
                continue
            rec(end + 1, cost + seg_cost[start][end])

    rec(0, 0)
    return best

def _random_seg_cost(rng, n):
    seg = [[0 for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(i, n):
            seg[i][j] = rng.randint(0, 20)
    return seg

def gen_small(rng):
    tuples = [
        ([], []),
        ([0], [[5]]),
        ([1], [[5]]),
        ([1, 2, 3], [[5, 10, 100], [0, 7, 20], [0, 0, 9]]),
        ([1, 2], [[1, 2], [0, 3]]),
        ([1, 1], [[4, 5], [0, 6]]),
        ([2, 3, 1], [[8, 9, 10], [0, 11, 12], [0, 0, 13]]),
        ([0, 0, 0], [[1, 2, 3], [0, 4, 5], [0, 0, 6]]),
        ([5, 5, 5, 5], [[1, 2, 3, 4], [0, 5, 6, 7], [0, 0, 8, 9], [0, 0, 0, 10]]),
    ]
    while len(tuples) < 30:
        n = rng.randint(0, 5)
        labels = [rng.randint(0, 7) for _ in range(n)]
        tuples.append((labels, _random_seg_cost(rng, n)))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 250
        labels = [rng.randint(0, (1 << 20) - 1) for _ in range(n)]
        seg = [[0 for _ in range(n)] for _ in range(n)]
        for i in range(n):
            for j in range(i, n):
                seg[i][j] = rng.randint(0, 10 ** 6)
        tuples.append((labels, seg))
    return tuples
