import random

SPEC = '''Weighted interval scheduling with transaction costs.

You are given T discrete time slots 0..T-1 and a capacity list capacities of length T. Each job is a tuple (start, end, weight, open_cost, close_cost), where 0 <= start < end <= T and the job occupies slots start, start+1, ..., end-1. Selecting a job costs open_cost + close_cost and yields weight. For every slot t, the number of selected jobs covering t must not exceed capacities[t]. Maximize sum(weight - open_cost - close_cost) over selected jobs. The empty selection is allowed and yields 0. If all feasible profits are negative, return 0. Return a single number; if all inputs are integers, return an integer.

Input limits: 0 <= n <= 1500 jobs, 0 <= T <= 1500 slots, 1 <= capacities[t] <= 3, 0 <= start < end <= T, 0 <= weight <= 1000000, 0 <= open_cost, close_cost <= 1000000. The solution must handle the largest sizes in about one second.

Worked example:
jobs = [(0, 2, 10, 1, 1), (1, 3, 9, 2, 0), (0, 1, 5, 0, 0), (2, 3, 6, 0, 0)]
capacities = [1, 1, 2, 1]
Select jobs 2, 1, and 3 by 0-based index: job 2 covers slot 0, job 1 covers slots 1-2, and job 3 covers slot 2. Slot 2 has capacity 2, so jobs 1 and 3 fit there. Profit = 5 + (9 - 2 - 0) + 6 = 18. Return 18.'''

ENTRY = "weighted_interval_scheduling_with_transaction_costs"

def brute(jobs, capacities):
    best = 0
    n = len(jobs)
    for mask in range(1, 1 << n):
        used = [0] * len(capacities)
        profit = 0
        ok = True
        for i in range(n):
            if (mask >> i) & 1:
                start, end, weight, open_cost, close_cost = jobs[i]
                for t in range(start, end):
                    used[t] += 1
                    if used[t] > capacities[t]:
                        ok = False
                        break
                if not ok:
                    break
                profit += weight - open_cost - close_cost
        if ok and profit > best:
            best = profit
    return best

def gen_small(rng):
    cases = [
        ([], []),
        ([(0, 1, 0, 0, 0)], [1]),
        ([(0, 1, 5, 2, 2)], [1]),
        ([(0, 2, 10, 1, 1)], [1, 1]),
        ([(0, 2, 10, 1, 1), (1, 3, 9, 0, 0)], [1, 1, 1]),
        ([(0, 1, 5, 0, 0), (1, 2, 5, 0, 0)], [1, 1]),
        ([(0, 2, 10, 0, 0), (0, 2, 10, 0, 0)], [1, 1]),
        ([(0, 2, 10, 0, 0), (0, 2, 10, 0, 0)], [2, 2]),
        ([(0, 2, 10, 5, 5)], [1, 1]),
        ([(0, 1, 1, 0, 0), (0, 1, 2, 0, 0)], [1]),
        ([(0, 3, 100, 0, 0), (0, 1, 1, 0, 0), (1, 2, 1, 0, 0), (2, 3, 1, 0, 0)], [1, 1, 1]),
        ([(0, 2, 5, 1, 1), (1, 3, 5, 1, 1)], [1, 1, 1]),
        ([(0, 2, 5, 1, 1), (1, 3, 5, 1, 1)], [1, 2, 1]),
        ([(0, 1, 0, 0, 0), (0, 1, 0, 0, 0)], [1]),
        ([(0, 2, 7, 2, 0), (1, 2, 7, 0, 2)], [1, 1]),
        ([(0, 2, 8, 0, 0), (1, 3, 8, 0, 0)], [1, 2, 1]),
        ([(0, 2, 4, 3, 0), (0, 2, 4, 0, 3)], [1, 1]),
        ([(0, 1, 9, 0, 0), (0, 1, 9, 0, 0)], [2]),
        ([(0, 3, 20, 1, 1), (0, 1, 6, 0, 0), (2, 3, 6, 0, 0)], [1, 1, 1]),
        ([(0, 2, 3, 0, 0), (1, 3, 3, 0, 0), (2, 3, 3, 0, 0)], [1, 1, 1, 1]),
    ]
    for _ in range(15):
        t = rng.randint(1, 4)
        n = rng.randint(0, 5)
        jobs = []
        for _ in range(n):
            start = rng.randint(0, t - 1)
            end = rng.randint(start + 1, t)
            jobs.append((start, end, rng.randint(0, 20), rng.randint(0, 4), rng.randint(0, 4)))
        capacities = [rng.randint(1, 2) for _ in range(t)]
        cases.append((jobs, capacities))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        t = 1400
        n = 1400
        jobs = []
        for _ in range(n):
            start = rng.randint(0, t - 1)
            end = rng.randint(start + 1, t)
            jobs.append((start, end, rng.randint(1, 100), rng.randint(0, 10), rng.randint(0, 10)))
        capacities = [rng.randint(1, 2) for _ in range(t)]
        cases.append((jobs, capacities))
    return cases
