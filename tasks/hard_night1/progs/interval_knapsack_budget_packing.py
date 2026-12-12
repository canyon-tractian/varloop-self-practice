import itertools

SPEC = '''
interval_knapsack_budget_packing(intervals, budget)

Task: given a laminar family of intervals, choose a subset of pairwise disjoint intervals whose total weight is at most budget and whose total profit is maximized.

Signature:
    interval_knapsack_budget_packing(intervals, budget)

Arguments:
    intervals: a list of 4-tuples (start, end, weight, profit)
    budget: a nonnegative integer

Rules:
    - start and end are integers with 0 <= start < end <= 10**9.
    - weight and profit are nonnegative integers.
    - The intervals are guaranteed to form a laminar family: for any two intervals, either they are disjoint or one contains the other.
    - A selected subset must be pairwise disjoint: for any two selected intervals, one ends at or before the other starts.
    - The sum of selected weights must be at most budget.
    - Maximize the sum of selected profits.
    - Return the maximum total profit as an integer. If no nonempty subset is feasible, return 0.
    - Tie-breaking is not needed because only the maximum profit is returned.

Input limits:
    - 0 <= len(intervals) <= 2000
    - 0 <= weight <= 100
    - 0 <= profit <= 1000
    - 0 <= budget <= 5000
    - The largest allowed inputs must be solved in about one second.

Worked example:
    intervals = [(0, 10, 2, 5), (1, 2, 1, 100), (3, 4, 1, 4), (5, 6, 1, 3)]
    budget = 3
    The intervals (1, 2, 1, 100), (3, 4, 1, 4), and (5, 6, 1, 3) are pairwise disjoint, have total weight 3, and total profit 107. Selecting the outer interval gives profit 5 and prevents selecting the inner intervals.
    Return 107.
'''

ENTRY = "interval_knapsack_budget_packing"

def brute(intervals, budget):
    best = 0
    n = len(intervals)
    for size in range(n + 1):
        for idxs in itertools.combinations(range(n), size):
            chosen = [intervals[i] for i in idxs]
            ok = True
            for i in range(len(chosen)):
                s1, e1, w1, p1 = chosen[i]
                for j in range(i + 1, len(chosen)):
                    s2, e2, w2, p2 = chosen[j]
                    if not (e1 <= s2 or e2 <= s1):
                        ok = False
                        break
                if not ok:
                    break
            if not ok:
                continue
            total_weight = 0
            total_profit = 0
            for s, e, w, p in chosen:
                total_weight += w
                total_profit += p
            if total_weight <= budget and total_profit > best:
                best = total_profit
    return best

def gen_small(rng):
    return [
        ([], 0),
        ([], 10),
        ([(0, 10, 1, 5)], 0),
        ([(0, 10, 1, 5)], 1),
        ([(0, 10, 0, 7)], 0),
        ([(0, 10, 2, 5), (0, 10, 2, 9)], 10),
        ([(0, 10, 1, 5), (2, 3, 1, 10)], 2),
        ([(0, 10, 1, 5), (2, 3, 1, 10), (4, 5, 1, 20)], 2),
        ([(0, 10, 1, 100), (2, 3, 1, 1), (4, 5, 1, 1)], 2),
        ([(0, 1, 1, 5), (2, 3, 1, 7), (4, 5, 1, 6)], 2),
        ([(0, 1, 1, 5), (2, 3, 1, 7), (4, 5, 1, 6), (6, 7, 1, 8)], 2),
        ([(0, 1, 1, 5), (2, 3, 1, 5)], 1),
        ([(0, 1, 1, 5), (2, 3, 1, 5)], 2),
        ([(0, 1, 1, 0), (2, 3, 1, 5)], 2),
        ([(0, 1, 0, 0), (2, 3, 1, 5)], 0),
        ([(0, 1, 0, 9)], 0),
        ([(0, 100, 1, 1), (10, 90, 1, 2), (20, 80, 1, 3), (30, 70, 1, 4)], 10),
        ([(0, 100, 5, 100), (0, 50, 1, 10), (50, 100, 1, 20)], 6),
        ([(0, 100, 10, 100), (0, 50, 1, 10), (50, 100, 1, 20)], 6),
        ([(0, 1000000000, 1, 1000)], 1),
        ([(999999995, 1000000000, 1, 100)], 1),
        ([(0, 10, 0, 0), (1, 2, 0, 0)], 0),
        ([(0, 10, 1, 5), (0, 5, 1, 100), (5, 10, 1, 100)], 2),
        ([(0, 10, 1, 100), (0, 5, 2, 50), (5, 10, 1, 60)], 2),
        ([(0, 10, 1, 100), (20, 30, 1, 50)], 2),
        ([(0, 10, 1, 100), (20, 30, 1, 50)], 1),
        ([(0, 10, 1, 5), (0, 10, 1, 9)], 1),
        ([(0, 10, 0, 1), (1, 2, 0, 100)], 0),
        ([(0, 1, 1, 5), (2, 3, 1, 6)], 2),
        ([(0, 2, 1, 3), (2, 4, 1, 4), (4, 6, 1, 5), (6, 8, 1, 6)], 2),
    ]

def gen_large(rng):
    result = []
    for _ in range(3):
        n = 2000
        nodes = [[0, 4096, 0, 0]]
        while len(nodes) < n:
            candidates = [i for i, node in enumerate(nodes) if node[1] - node[0] >= 2]
            if not candidates:
                break
            i = rng.choice(candidates)
            s, e = nodes[i][0], nodes[i][1]
            mid = (s + e) // 2
            if mid == s:
                mid = s + 1
            if mid == e:
                mid = e - 1
            nodes.append([s, mid, 0, 0])
            nodes.append([mid, e, 0, 0])
        for node in nodes:
            node[2] = rng.randint(1, 5)
            node[3] = rng.randint(1, 100)
        intervals = [(node[0], node[1], node[2], node[3]) for node in nodes]
        result.append((intervals, 1000))
    return result
