SPEC = '''
submodular_threshold_count_batch(values, costs, budget, thresholds)

You are given n items. Item i has integer value values[i] and integer nonnegative cost costs[i].
The monotone submodular function is encoded by its pointwise values:
    f(S) = max(values[i] for i in S) for nonempty S, and f(empty) = -1.
For a threshold t, define need(t) as the minimum total cost of a nonempty subset S such that f(S) >= t.
If no such subset exists, need(t) is infinite.
Return the number of thresholds t in thresholds for which need(t) <= budget.
Duplicate thresholds are counted separately. Empty values or empty thresholds return 0.

Input limits: 0 <= n <= 200000, 0 <= len(thresholds) <= 200000, and all values, costs, budget, and thresholds are integers in [0, 1000000000]. Costs are nonnegative. The solution must handle the largest sizes in about one second.

Worked example:
    values = [5, 3, 4]
    costs = [10, 1, 2]
    budget = 5
    thresholds = [4, 5, 6]
    returns 1
    Explanation: need(4) = 2 because item 2 has value 4 and cost 2, so 2 <= 5. need(5) = 10 because only item 0 has value 5 and its cost is 10. need(6) does not exist. Only threshold 4 qualifies.
'''

ENTRY = "submodular_threshold_count_batch"

def brute(values, costs, budget, thresholds):
    n = len(values)
    total = 0
    for t in thresholds:
        ok = False
        for mask in range(1, 1 << n):
            cost = 0
            best = -1
            for i in range(n):
                if (mask >> i) & 1:
                    cost += costs[i]
                    if values[i] > best:
                        best = values[i]
            if cost <= budget and best >= t:
                ok = True
                break
        if ok:
            total += 1
    return total

def gen_small(rng):
    cases = [
        ([], [], 0, []),
        ([], [], 5, [1, 2]),
        ([7], [3], 2, [7, 8]),
        ([7], [3], 3, [7, 8]),
        ([5, 5], [1, 2], 2, [5]),
        ([5, 5], [1, 2], 1, [5]),
        ([1, 2, 3], [10, 1, 1], 2, [2, 3, 4]),
        ([9, 1, 8, 2], [5, 1, 4, 1], 5, [2, 3, 9]),
        ([0, 0, 0], [0, 0, 0], 0, [0]),
        ([10, 0, 10], [1, 100, 1], 2, [10, 0]),
        ([4, 4, 4], [3, 3, 3], 6, [4, 5]),
        ([2, 2, 2, 2], [1, 1, 1, 1], 2, [2, 3]),
        ([6, 1, 5, 1], [2, 1, 2, 1], 3, [5, 6, 1]),
        ([8, 7, 6, 5, 4], [1, 2, 3, 4, 5], 3, [5, 6, 7, 8]),
        ([3, 3, 3, 3, 3], [2, 2, 2, 2, 2], 4, [3, 4]),
        ([1, 2, 3, 4, 5, 6], [6, 5, 4, 3, 2, 1], 5, [3, 6]),
        ([5, 4, 3, 2, 1], [1, 1, 1, 1, 1], 2, [1, 2, 3, 4, 5]),
        ([2, 2, 1], [1, 1, 1], 1, [1, 2, 3]),
        ([7, 7, 7, 7], [4, 4, 4, 4], 8, [7, 8]),
        ([1, 1, 2, 2, 3, 3], [1, 2, 1, 2, 1, 2], 3, [2, 3]),
        ([9, 8, 7, 6, 5, 4, 3], [1, 1, 1, 1, 1, 1, 1], 3, [4, 5, 6, 7, 8, 9]),
        ([5, 5, 5, 5, 5, 5], [1, 1, 1, 1, 1, 1], 5, [5, 6]),
        ([1, 2, 3, 4, 5, 6, 7], [7, 6, 5, 4, 3, 2, 1], 4, [4, 5, 6, 7]),
        ([3, 3, 3, 3, 3, 3, 3], [1, 2, 3, 4, 5, 6, 7], 6, [3, 4]),
        ([10, 9, 8, 7, 6, 5, 4, 3, 2, 1], [1, 1, 1, 1, 1, 1, 1, 1, 1, 1], 5, [5, 10]),
    ]
    while len(cases) < 25:
        n = rng.randint(0, 5)
        values = [rng.randint(0, 4) for _ in range(n)]
        costs = [rng.randint(0, 3) for _ in range(n)]
        budget = rng.randint(0, 4)
        thresholds = [rng.randint(0, 5) for _ in range(rng.randint(0, 4))]
        cases.append((values, costs, budget, thresholds))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        values = [rng.randint(0, 1000000000) for _ in range(n)]
        costs = [rng.randint(0, 1000000000) for _ in range(n)]
        budget = rng.randint(0, 1000000000)
        thresholds = [rng.randint(0, 1000000000) for _ in range(200000)]
        cases.append((values, costs, budget, thresholds))
    return cases
