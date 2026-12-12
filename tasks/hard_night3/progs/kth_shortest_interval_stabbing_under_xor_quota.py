import random

SPEC = '''kth_shortest_interval_stabbing_under_xor_quota(intervals, quotas, k, xor_quota)

You are given n intervals. Each interval i is [l_i, r_i] with integers 0 <= l_i <= r_i <= 10^9. You are also given quotas q_i with 0 <= q_i <= 2, a positive integer k, and an xor quota xor_quota with 0 <= xor_quota <= 2^20.

A test point is chosen from the candidate set C = {l_i, r_i : 0 <= i < n}. A set S of distinct candidate test points covers interval i with multiplicity |{x in S : l_i <= x <= r_i}|. The cost of S is sum(S). The xor of S is the xor of its elements, with xor(empty set) = 0.

A set S is valid if, for every interval i, its coverage multiplicity is at least q_i, and xor(S) <= xor_quota. Return the kth smallest cost among all valid sets, counting sets with equal cost separately. If fewer than k valid sets exist, return -1.

Limits: 0 <= n <= 60; 0 <= l_i <= r_i <= 10^9; 0 <= q_i <= 2; 1 <= k <= 1000; 0 <= xor_quota <= 2^20. The solution must handle the largest sizes in about a second.

Worked example: intervals = [[0, 10], [20, 30]], quotas = [1, 1], k = 1, xor_quota = 100. Candidate points are {0, 10, 20, 30}. The cheapest valid set is {0, 20}: it covers both intervals, has cost 20, and xor({0, 20}) = 20 <= 100. Return 20.
'''

ENTRY = "kth_shortest_interval_stabbing_under_xor_quota"


def brute(intervals, quotas, k, xor_quota):
    cand = sorted({x for iv in intervals for x in iv})
    valid_costs = []
    for mask in range(1 << len(cand)):
        S = [cand[i] for i in range(len(cand)) if (mask >> i) & 1]
        ok = True
        for iv, q in zip(intervals, quotas):
            cnt = sum(1 for x in S if iv[0] <= x <= iv[1])
            if cnt < q:
                ok = False
                break
        if not ok:
            continue
        x = 0
        for v in S:
            x ^= v
        if x > xor_quota:
            continue
        valid_costs.append(sum(S))
    valid_costs.sort()
    if len(valid_costs) < k:
        return -1
    return valid_costs[k - 1]


def gen_small(rng):
    cases = [
        ([], [], 1, 0),
        ([], [], 2, 0),
        ([], [], 1, 100),
        ([[0, 10]], [0], 1, 0),
        ([[0, 10]], [1], 1, 0),
        ([[0, 10]], [1], 1, 10),
        ([[0, 10]], [1], 2, 10),
        ([[0, 10]], [1], 4, 10),
        ([[0, 10]], [2], 1, 10),
        ([[0, 10]], [2], 1, 9),
        ([[5, 5]], [1], 1, 5),
        ([[5, 5]], [2], 1, 0),
        ([[0, 0], [10, 10]], [1, 1], 1, 10),
        ([[0, 0], [10, 10]], [1, 1], 1, 9),
        ([[0, 10], [0, 10]], [1, 1], 2, 10),
        ([[0, 10], [0, 10]], [2, 2], 1, 10),
        ([[0, 3], [4, 7], [8, 9]], [1, 1, 1], 1, 15),
        ([[0, 3], [4, 7], [8, 9]], [2, 2, 2], 1, 15),
        ([[1, 2], [3, 4]], [1, 1], 2, 7),
        ([[0, 1], [2, 3], [4, 5]], [1, 1, 1], 3, 7),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 4)
        intervals = []
        for _ in range(n):
            l = rng.randint(0, 4)
            r = l + rng.randint(0, 2)
            intervals.append([l, r])
        quotas = [rng.randint(0, 2) for _ in range(n)]
        k = rng.randint(1, 4)
        xor_quota = rng.randint(0, 15)
        cases.append((intervals, quotas, k, xor_quota))
    return cases


def gen_large(rng):
    intervals = [[2 * i, 2 * i + 1] for i in range(60)]
    return [
        (intervals, [1] * 60, 1, 2 ** 20),
        (intervals, [2] * 60, 1, 2 ** 20),
        (intervals, [1] * 60, 3, 2 ** 20),
    ]
