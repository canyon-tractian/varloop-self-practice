import itertools

SPEC = '''
weighted_slot_matching_for_deadline_products(deadlines, slot_starts, slot_ends, slot_costs, forbidden)

You are given n jobs and m slots. Each job i has a deadline deadlines[i]. Each slot j is the inclusive integer time interval [slot_starts[j], slot_ends[j]] and has a nonnegative integer cost slot_costs[j]. Job i may be assigned to slot j only if:
1. slot_ends[j] <= deadlines[i]; and
2. slot j does not overlap any forbidden interval [l, r] listed in forbidden[i]. Intervals are inclusive integer ranges, and [s, e] overlaps [l, r] iff max(s, l) <= min(e, r).

Each job is assigned to at most one slot, and each slot is used by at most one job. Minimize the sum of slot_costs[j] over all chosen slots. Return the minimum total cost as a single integer. If no valid assignment exists, return -1. If multiple assignments have the same minimum cost, only the cost is returned.

Input size limits: 0 <= n, m <= 220. All deadlines, slot_starts, slot_ends, forbidden interval endpoints, and costs are integers between 0 and 10^9. slot_starts[j] <= slot_ends[j]. The total number of forbidden intervals across all jobs is at most 400. The solution must handle the largest inputs in about one second.

Worked example:
deadlines = [10, 20]
slot_starts = [1, 5, 15]
slot_ends = [4, 8, 18]
slot_costs = [100, 50, 80]
forbidden = [[], [[6, 7]]]
Output: 130
Reason: job 1 can use slot 1 at cost 50, and job 2 can use slot 2 at cost 80; slot 1 overlaps job 2's forbidden interval, and slot 2 is after job 1's deadline.
'''

ENTRY = "weighted_slot_matching_for_deadline_products"

def brute(deadlines, slot_starts, slot_ends, slot_costs, forbidden):
    n = len(deadlines)
    m = len(slot_starts)
    if m < n:
        return -1
    best = None
    for perm in itertools.permutations(range(m), n):
        total = 0
        ok = True
        for i, j in enumerate(perm):
            s = slot_starts[j]
            e = slot_ends[j]
            if e > deadlines[i]:
                ok = False
                break
            for interval in forbidden[i]:
                l, r = interval
                if max(s, l) <= min(e, r):
                    ok = False
                    break
            if not ok:
                break
            total += slot_costs[j]
        if ok:
            if best is None or total < best:
                best = total
    return -1 if best is None else best

def gen_small(rng):
    cases = [
        ([], [], [], [], []),
        ([10], [1], [5], [7], [[]]),
        ([4], [1], [5], [7], [[]]),
        ([10], [1], [5], [7], [[[2, 3]]]),
        ([10], [1], [5], [7], [[[5, 9]]]),
        ([10], [1], [5], [7], [[[6, 9]]]),
        ([10], [1, 3], [2, 4], [5, 5], [[]]),
        ([10 ** 9], [0], [10 ** 9], [10 ** 9], [[]]),
        ([5, 5], [1, 2], [2, 3], [1, 2], [[], []]),
        ([5, 5], [1, 2], [2, 3], [1, 2], [[[1, 2]], [[2, 3]]]),
        ([10, 10], [1, 10], [2, 11], [5, 6], [[], []]),
        ([10, 10], [1, 10], [2, 11], [5, 6], [[[1, 2]], []]),
        ([10, 10], [1, 10], [2, 11], [5, 6], [[], [[10, 11]]]),
        ([10, 10], [1, 10], [2, 11], [5, 6], [[[1, 2]], [[10, 11]]]),
    ]
    while len(cases) < 28:
        n = rng.randint(0, 3)
        m = rng.randint(0, 3)
        deadlines = [rng.randint(0, 20) for _ in range(n)]
        starts = [rng.randint(0, 20) for _ in range(m)]
        ends = [s + rng.randint(0, 5) for s in starts]
        costs = [rng.randint(0, 100) for _ in range(m)]
        forbidden = []
        for _ in range(n):
            intervals = []
            for _ in range(rng.randint(0, 2)):
                l = rng.randint(0, 20)
                r = l + rng.randint(0, 3)
                intervals.append([l, r])
            forbidden.append(intervals)
        cases.append((deadlines, starts, ends, costs, forbidden))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 220
        m = 220
        deadlines = [i + 1 for i in range(n)]
        starts = list(range(n))
        ends = [i + 1 for i in range(n)]
        costs = [rng.randint(1, 1000) for _ in range(m)]
        forbidden = [[[1000 + i, 1001 + i]] for i in range(n)]
        cases.append((deadlines, starts, ends, costs, forbidden))
    return cases
