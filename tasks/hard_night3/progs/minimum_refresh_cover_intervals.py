import random

SPEC = '''
minimum_refresh_cover_intervals(intervals, costs)

You are given integer positions 0, 1, ..., n-1, where n = len(costs).
Each position i has a nonnegative integer refresh cost costs[i].
A refresh at position i toggles the parity of that cell.

Each interval is a list [left, right, parity], inclusive, with 0 <= left <= right < n and parity in {0, 1}.
For every interval, the parity of the number of refreshed positions inside [left, right] must equal parity: 0 means even, 1 means odd.

Choose a set S of positions minimizing sum(costs[i] for i in S).
Return a tuple (total_cost, chosen_positions), where chosen_positions is the sorted list of chosen positions.
Among all minimum-cost solutions, return the one whose sorted chosen_positions list is lexicographically smallest.
If no feasible set exists, return None. Instances are guaranteed to be feasible.

Input size limits: n <= 30, len(intervals) <= 80, costs[i] are nonnegative integers <= 10^9, and intervals are within [0, n-1].
The solution must handle the largest sizes in about one second.

Worked example:
intervals = [[0, 1, 1], [2, 3, 0]]
costs = [3, 2, 5, 1]
The first interval needs an odd number of refreshes in positions 0..1; the cheapest choice is position 1 with cost 2.
The second interval needs an even number of refreshes in positions 2..3; the cheapest choice is no refreshes with cost 0.
Return (2, [1]).
'''

ENTRY = "minimum_refresh_cover_intervals"


def brute(intervals, costs):
    n = len(costs)
    best = None
    for mask in range(1, 1 << n):
        chosen = [i for i in range(n) if (mask >> i) & 1]
        ok = True
        for interval in intervals:
            left, right, parity = interval
            parity_sum = sum(1 for i in range(left, right + 1) if (mask >> i) & 1) % 2
            if parity_sum != parity:
                ok = False
                break
        if not ok:
            continue
        cost = sum(costs[i] for i in chosen)
        key = (cost, tuple(chosen))
        if best is None or key < best:
            best = key
    if best is None:
        return None
    return (best[0], list(best[1]))


def gen_small(rng):
    cases = [
        ([], []),
        ([], [9]),
        ([[0, 0, 1]], [4]),
        ([[0, 0, 0]], [4]),
        ([[0, 1, 1]], [3, 2]),
        ([[0, 1, 0]], [3, 2]),
        ([[0, 2, 1]], [1, 1, 1]),
        ([[0, 1, 1], [1, 2, 1]], [5, 1, 5]),
        ([[0, 2, 0]], [2, 2, 2]),
        ([[0, 2, 1]], [0, 0, 0]),
        ([[0, 0, 1], [0, 0, 0]], [1]),
        ([[0, 1, 1], [0, 1, 0]], [1, 1]),
        ([[0, 1, 1], [0, 1, 1]], [2, 1]),
        ([[0, 3, 1]], [4, 3, 2, 1]),
        ([[0, 3, 0]], [4, 3, 2, 1]),
        ([[0, 1, 1], [2, 3, 1]], [5, 1, 5, 1]),
        ([[0, 1, 1], [2, 3, 1]], [1, 5, 1, 5]),
        ([[0, 2, 1], [1, 3, 1]], [1, 1, 1, 1]),
        ([[0, 0, 1], [1, 1, 1], [2, 2, 1]], [3, 2, 1]),
        ([[0, 2, 1], [0, 2, 1]], [1, 1, 1]),
        ([[0, 1, 1], [1, 2, 0]], [2, 2, 2]),
        ([[0, 0, 1], [0, 1, 0]], [1, 1]),
        ([[0, 2, 1], [0, 2, 0]], [1, 1, 1]),
        ([[0, 1, 1], [0, 1, 0], [0, 1, 1]], [1, 1]),
        ([[0, 0, 1]], [0]),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 4)
        costs = [rng.randint(0, 5) for _ in range(n)]
        intervals = []
        for _ in range(rng.randint(0, 3)):
            if n == 0:
                break
            left = rng.randint(0, n - 1)
            right = rng.randint(left, n - 1)
            parity = rng.randint(0, 1)
            intervals.append([left, right, parity])
        cases.append((intervals, costs))
    return cases[:30]


def gen_large(rng):
    n = 30
    cases = []

    costs = [rng.randint(1, 100) for _ in range(n)]
    parities = [rng.randint(0, 1) for _ in range(n)]
    cases.append(([[0, i, parities[i]] for i in range(n)], costs))

    costs = [rng.randint(1, 100) for _ in range(n)]
    parities = [rng.randint(0, 1) for _ in range(n)]
    cases.append(([[i, n - 1, parities[i]] for i in range(n)], costs))

    costs = [rng.randint(1, 100) for _ in range(n)]
    parities = [rng.randint(0, 1) for _ in range(n)]
    cases.append(([[i, i, parities[i]] for i in range(n)], costs))

    return cases
