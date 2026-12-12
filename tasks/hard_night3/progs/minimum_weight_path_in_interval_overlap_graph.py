SPEC = '''
minimum_weight_path_in_interval_overlap_graph(intervals, weights, required)

You are given n intervals. Each interval i is [l_i, r_i] with integer endpoints l_i <= r_i.
Each interval i has a nonnegative integer weight w_i.

Define the order key of interval i as (l_i, r_i, i).
Two distinct intervals i and j overlap iff max(l_i, l_j) <= min(r_i, r_j).
There is a directed edge i -> j iff key(j) > key(i) and i and j overlap.

A path is a sequence of distinct interval indices starting at required[0], ending at required[-1],
visiting every index in required in the given order, and where every consecutive pair is connected
by a directed edge. The cost of a path is the sum of w_i over all visited intervals.
If required is empty, the cost is 0. If required has one element, the cost is its weight.

Return the minimum possible path cost, or -1 if no such path exists.

Input size limits: 0 <= n <= 800, 0 <= len(required) <= 60, weights are integers from 0 to 10^9,
and endpoints are integers from 0 to 10^9. The solution must handle the largest sizes in about one second.

Worked example:
intervals = [[0, 5], [4, 6], [7, 10]]
weights = [1, 2, 3]
required = [0, 2]
Intervals 0 and 2 do not overlap, but 0 overlaps 1 and 1 overlaps 2.
The minimum path is 0 -> 1 -> 2 with cost 1 + 2 + 3 = 6.
Return 6.
'''

ENTRY = "minimum_weight_path_in_interval_overlap_graph"


def brute(intervals, weights, required):
    n = len(intervals)

    def key(i):
        return (intervals[i][0], intervals[i][1], i)

    def overlap(i, j):
        return max(intervals[i][0], intervals[j][0]) <= min(intervals[i][1], intervals[j][1])

    def edge(i, j):
        return key(j) > key(i) and overlap(i, j)

    if not required:
        return 0
    if len(required) == 1:
        return weights[required[0]]

    best = None
    visited = {required[0]}

    def dfs(cur, req_count, cost, visited):
        nonlocal best
        if req_count == len(required):
            if cur == required[-1]:
                if best is None or cost < best:
                    best = cost
            return
        for j in range(n):
            if j in visited:
                continue
            if j in required and required.index(j) != req_count:
                continue
            if not edge(cur, j):
                continue
            visited.add(j)
            dfs(j, req_count + (1 if j in required else 0), cost + weights[j], visited)
            visited.remove(j)

    dfs(required[0], 1, weights[required[0]], visited)
    return -1 if best is None else best


def gen_small(rng):
    cases = [
        ([], [], []),
        ([[0, 10]], [5], [0]),
        ([[0, 10], [20, 30]], [1, 2], [0, 1]),
        ([[0, 10], [5, 15]], [3, 4], [0, 1]),
        ([[0, 10], [5, 15], [7, 8]], [1, 2, 100], [0, 2]),
        ([[0, 10], [0, 10]], [5, 7], [0, 1]),
        ([[0, 5], [0, 10]], [1, 2], [0, 1]),
        ([[0, 10], [20, 30]], [1, 2], [1, 0]),
        ([[0, 10], [5, 15]], [0, 0], [0, 1]),
        ([[0, 10], [20, 30]], [9, 9], [0]),
        ([[0, 10]], [5], []),
        ([[0, 5], [4, 6], [7, 10]], [1, 2, 3], [0, 2]),
        ([[0, 5], [4, 6], [7, 10]], [1, 2, 3], [0, 1, 2]),
        ([[0, 10], [1, 2], [3, 4]], [1, 2, 3], [0, 2, 1]),
        ([[0, 10], [5, 15]], [10 ** 9, 10 ** 9], [0, 1]),
        ([[0, 10], [0, 10]], [5, 5], [0, 1]),
        ([[0, 10], [5, 15], [7, 20]], [1, 2, 3], [0, 1, 2]),
        ([[0, 1], [2, 3]], [1, 2], [0, 1]),
        ([[0, 5], [5, 10]], [1, 2], [0, 1]),
        ([[0, 4], [5, 10]], [1, 2], [0, 1]),
        ([[0, 10], [5, 15]], [1, 2], [1, 0]),
        ([[0, 10], [5, 15], [7, 20]], [1, 100, 2], [0, 2]),
        ([[0, 10]], [0], [0]),
        ([[0, 10], [5, 15], [7, 20]], [4, 1, 9], [0, 2]),
        ([[0, 3], [2, 4], [3, 5], [4, 6]], [1, 1, 1, 1], [0, 3]),
        ([[0, 10], [1, 2], [3, 4], [5, 6]], [1, 2, 3, 4], [0, 3]),
    ]
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 800
        intervals = []
        for i in range(n):
            l = rng.randint(0, 100)
            r = l + rng.randint(0, 80)
            intervals.append([l, r])
        order = sorted(range(n), key=lambda i: (intervals[i][0], intervals[i][1], i))
        weights = [rng.randint(0, 100) for _ in range(n)]
        required = order[::20]
        cases.append((intervals, weights, required))
    return cases
