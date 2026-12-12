import random

SPEC = '''
minimum_interval_parity_toggle_cost(n, intervals, parities)

Items are numbered 1 through n. intervals is a list of [l, r] intervals, inclusive, with 1 <= l <= r <= n. parities is a list of 0/1 values with the same length as intervals. The intervals are laminar: for any two intervals, either one contains the other or they are disjoint.

We may toggle any subset of items at cost 1 per toggled item. For every interval i, the parity (xor) of the toggled items inside [l_i, r_i] must equal parities[i].

Return the minimum total toggle cost. If no subset satisfies all constraints, return -1.

Input size limits: n up to 20000, number of intervals up to 40000, intervals laminar. A solution must handle the largest sizes in about a second.

Worked example:
minimum_interval_parity_toggle_cost(4, [[1, 4], [1, 2], [3, 4]], [1, 0, 1]) returns 1.
'''

ENTRY = "minimum_interval_parity_toggle_cost"

def brute(n, intervals, parities):
    best = None
    for mask in range(0, 1 << n):
        ok = True
        for interval, p in zip(intervals, parities):
            l, r = interval
            parity = 0
            for j in range(l, r + 1):
                if (mask >> (j - 1)) & 1:
                    parity ^= 1
            if parity != p:
                ok = False
                break
        if ok:
            cost = bin(mask).count("1")
            if best is None or cost < best:
                best = cost
    if best is None:
        return -1
    return best

def gen_small(rng):
    return [
        (1, [], []),
        (1, [[1, 1]], [0]),
        (1, [[1, 1]], [1]),
        (2, [[1, 2]], [0]),
        (2, [[1, 2]], [1]),
        (2, [[1, 1], [2, 2]], [1, 1]),
        (2, [[1, 1], [2, 2]], [1, 0]),
        (2, [[1, 2], [1, 1], [2, 2]], [1, 0, 0]),
        (3, [[1, 3]], [1]),
        (3, [[1, 3], [1, 2], [3, 3]], [1, 0, 1]),
        (3, [[1, 3], [1, 2], [3, 3]], [0, 0, 1]),
        (4, [[1, 4], [1, 2], [3, 4]], [1, 0, 1]),
        (4, [[1, 4], [1, 2], [3, 4]], [0, 0, 0]),
        (4, [[1, 4], [1, 2], [3, 4]], [1, 1, 1]),
        (4, [[1, 4], [1, 2], [3, 4]], [0, 1, 1]),
        (4, [[1, 4], [1, 3], [2, 3]], [0, 1, 1]),
        (5, [[1, 5], [1, 2], [3, 5]], [0, 1, 1]),
        (5, [[1, 5], [1, 2], [3, 5]], [1, 1, 1]),
        (5, [[1, 5], [1, 3], [4, 5]], [1, 0, 1]),
        (2, [[1, 2], [1, 1]], [1, 1]),
        (2, [[1, 2], [1, 1]], [0, 1]),
        (3, [[1, 3], [1, 1], [2, 3]], [1, 1, 0]),
        (3, [[1, 3], [1, 1], [2, 3]], [0, 1, 0]),
        (4, [[1, 4], [1, 1], [2, 4]], [1, 1, 0]),
        (4, [[1, 4], [1, 1], [2, 4]], [0, 1, 0]),
        (4, [[1, 4], [1, 2], [3, 4], [1, 1], [2, 2], [3, 3], [4, 4]], [0, 0, 0, 1, 1, 1, 1]),
        (4, [[1, 4], [1, 2], [3, 4], [1, 1], [2, 2], [3, 3], [4, 4]], [1, 0, 0, 1, 1, 1, 1]),
        (5, [[1, 5], [1, 2], [3, 5], [3, 4], [5, 5]], [0, 1, 1, 0, 1]),
        (5, [[1, 5], [1, 2], [3, 5], [3, 4], [5, 5]], [1, 1, 1, 0, 1]),
        (4, [[1, 4], [1, 2], [3, 4], [1, 1], [2, 2], [3, 3], [4, 4]], [1, 0, 0, 1, 1, 1, 0]),
    ]

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 20000
        intervals = [[1, n]]
        parities = [rng.randint(0, 1)]
        stack = [(1, n)]
        while stack:
            l, r = stack.pop()
            if r - l + 1 < 2:
                continue
            mid = rng.randint(l, r - 1)
            left = (l, mid)
            right = (mid + 1, r)
            intervals.append([left[0], left[1]])
            intervals.append([right[0], right[1]])
            parities.append(rng.randint(0, 1))
            parities.append(rng.randint(0, 1))
            stack.append(left)
            stack.append(right)
        cases.append((n, intervals, parities))
    return cases
