SPEC = '''
Given weighted intervals and a weight budget, report the r-th largest interval weight for many (k, r) queries.

Function signature:
weighted_interval_rank_by_weight_budget(intervals, queries)

Input:
- intervals: list of [l, r, w], where 0 <= l < r <= 10^9 and 1 <= w <= 10^9.
- queries: list of [k, r], where 0 <= k <= 10^9 is a weight budget and 1 <= r <= 10^6 is a positive rank.

For each query [k, r]:
- Consider intervals whose weight w satisfies w <= k.
- Sort those weights in descending order.
- If there are fewer than r such intervals, the answer is -1; otherwise the answer is the r-th largest weight (1-based).
Return a list of integers, one answer per query, in the same order.

Limits: up to 150,000 intervals and up to 15,000 queries per test. A solution must handle the largest tests in about one second.

Worked example:
intervals = [[1, 4, 5], [2, 6, 3], [3, 5, 7], [4, 9, 2]]
queries = [[5, 1], [5, 2], [5, 3], [5, 4], [3, 1]]
Answers: [5, 3, 2, -1, 3].
'''

ENTRY = "weighted_interval_rank_by_weight_budget"

def brute(intervals, queries):
    answers = []
    for q in queries:
        k, r = q
        weights = [w for l, rr, w in intervals if w <= k]
        weights.sort(reverse=True)
        if r < 1 or r > len(weights):
            answers.append(-1)
        else:
            answers.append(weights[r - 1])
    return answers

def gen_small(rng):
    cases = [
        ([], [[5, 1]]),
        ([[1, 2, 3]], [[3, 1], [3, 2]]),
        ([[1, 2, 5], [2, 3, 5], [3, 4, 5]], [[5, 1], [5, 2], [5, 3], [5, 4]]),
        ([[1, 2, 1], [2, 3, 2], [3, 4, 3]], [[0, 1], [1, 1], [2, 2]]),
        ([[1, 10, 100]], [[99, 1], [100, 1]]),
        ([[1, 2, 7], [3, 4, 7]], [[6, 1], [7, 1], [7, 2]]),
        ([[1, 2, 9], [2, 3, 8], [3, 4, 7], [4, 5, 6]], [[10, 1], [10, 4], [10, 5]]),
        ([[5, 6, 1], [1, 2, 1]], [[1, 1], [1, 2]]),
    ]
    while len(cases) < 25:
        n = rng.randint(0, 6)
        intervals = []
        for _ in range(n):
            l = rng.randint(0, 5)
            r = l + rng.randint(1, 3)
            w = rng.randint(1, 5)
            intervals.append([l, r, w])
        q = rng.randint(1, 4)
        queries = [[rng.randint(0, 6), rng.randint(1, 4)] for _ in range(q)]
        cases.append((intervals, queries))
    return cases[:25]

def gen_large(rng):
    tests = []
    for _ in range(3):
        intervals = []
        for _ in range(150000):
            l = rng.randint(0, 10**9 - 10**6)
            r = l + rng.randint(1, 10**6)
            w = rng.randint(1, 10**9)
            intervals.append([l, r, w])
        queries = [[rng.randint(0, 10**9), rng.randint(1, 5)] for _ in range(15000)]
        tests.append((intervals, queries))
    return tests
