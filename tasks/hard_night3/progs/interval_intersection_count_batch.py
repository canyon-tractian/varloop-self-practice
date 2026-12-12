import random

SPEC = '''interval_intersection_count_batch(intervals, target, queries)
You are given N intervals [l_i, r_i], sorted by left endpoint ascending (ties broken by right endpoint). You are given a fixed target interval [L, R] with L <= R. You are given M integer query left endpoints q_1, ..., q_M.
Return a list of M integers. For each q_j, return the number of intervals [l_i, r_i] such that l_i <= q_j and [l_i, r_i] intersects [L, R]. Two intervals intersect when l_i <= R and r_i >= L (endpoints are inclusive).
Input limits: 0 <= N <= 80000, 0 <= M <= 80000, -10^9 <= l_i, r_i, L, R, q_j <= 10^9, l_i <= r_i, and L <= R. The solution must handle the largest inputs in about one second.
Example: intervals=[[1,4],[3,5],[10,12]], target=[4,6], queries=[3,5,10]. The intervals [1,4] and [3,5] intersect the target; [10,12] does not. For q=3, the intervals with l <= 3 are [1,4] and [3,5], so the answer is 2. For q=5, the same two intervals qualify, so the answer is 2. For q=10, all three intervals have l <= 10, but only [1,4] and [3,5] intersect, so the answer is 2. Return [2,2,2].'''

ENTRY = "interval_intersection_count_batch"

def brute(intervals, target, queries):
    L, R = target
    answers = []
    for q in queries:
        count = 0
        for interval in intervals:
            l, r = interval
            if l <= q and l <= R and r >= L:
                count += 1
        answers.append(count)
    return answers

def gen_small(rng):
    cases = [
        ([], [0, 10], [0, 5, 10]),
        ([[5, 5]], [5, 5], [5, 4, 6]),
        ([[1, 10]], [3, 4], [0, 1, 10, 11]),
        ([[1, 2], [1, 3], [1, 4]], [2, 3], [1, 0, 2]),
        ([[0, 0], [10, 10]], [5, 6], [0, 5, 10]),
        ([[1, 5], [5, 10]], [5, 5], [5, 4, 6]),
        ([[-5, -1], [1, 5]], [0, 0], [-10, 0, 10]),
        ([[-5, 5]], [0, 0], [-5, 0, 5]),
        ([[0, 100]], [50, 60], [0, 50, 60, 100, 101]),
        ([[2, 8], [3, 4], [5, 7]], [4, 5], [3, 4, 5, 6, 8]),
        ([[1, 100], [2, 3], [4, 5]], [2, 5], [1, 2, 3, 4, 5, 6]),
        ([[10, 20], [30, 40]], [25, 35], [10, 25, 30, 40]),
        ([[1, 10], [2, 3], [4, 5], [6, 7]], [3, 6], [2, 3, 4, 5, 6, 7]),
        ([[0, 0], [0, 0], [0, 0]], [0, 0], [0]),
        ([[-100, -50], [50, 100]], [-60, 60], [-100, -50, 0, 50, 100]),
        ([[1, 2], [3, 4], [5, 6], [7, 8]], [2, 7], [1, 2, 3, 4, 5, 6, 7, 8]),
        ([[1, 10], [1, 20], [1, 30]], [15, 25], [1, 10, 15, 25, 30]),
        ([[0, 10], [20, 30], [40, 50]], [10, 20], [0, 10, 20, 30, 40, 50]),
        ([[5, 5], [5, 10], [10, 10]], [5, 10], [5, 10]),
        ([[-10, -1], [1, 10]], [0, 0], [-10, -1, 0, 1, 10]),
        ([[1, 100]], [50, 50], [1, 50, 100]),
        ([[1, 2], [2, 3], [3, 4]], [2, 3], [2, 3]),
        ([[0, 0], [0, 0]], [0, 0], [0, 1, -1]),
        ([[100, 200]], [0, 1000], [0, 100, 200, 1000]),
        ([[1, 1], [2, 2], [3, 3], [4, 4]], [2, 3], [2, 3, 4]),
    ]
    for _ in range(12):
        n = rng.randint(0, 6)
        intervals = []
        for _ in range(n):
            l = rng.randint(-20, 20)
            r = l + rng.randint(0, 10)
            intervals.append([l, r])
        intervals.sort(key=lambda item: (item[0], item[1]))
        L = rng.randint(-20, 20)
        R = L + rng.randint(0, 10)
        m = rng.randint(0, 6)
        queries = [rng.randint(-25, 25) for _ in range(m)]
        cases.append((intervals, [L, R], queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 80000
        m = 80000
        lefts = sorted(rng.randint(-10**9, 10**9 - 1000) for _ in range(n))
        intervals = [[l, l + rng.randint(0, 1000)] for l in lefts]
        intervals.sort(key=lambda item: (item[0], item[1]))
        L = rng.randint(-10**9, 10**9 - 1000)
        R = L + rng.randint(0, 1000)
        queries = [rng.randint(-10**9, 10**9) for _ in range(m)]
        cases.append((intervals, [L, R], queries))
    return cases
