SPEC = '''
longest_weighted_chain_in_shifted_interval_graph(intervals)

You are given a list of n intervals. Each interval is a tuple (left, right, weight, shift), where left <= right and all four values are integers.

For interval i, its shifted copy is the closed interval [left + shift, right + shift].

A chain is a subset of intervals that can be ordered i_1, ..., i_k such that:
1. For every t from 1 to k - 1, the shifted copy of i_t ends at or before the shifted copy of i_(t + 1) starts:
   right(i_t) + shift(i_t) <= left(i_(t + 1)) + shift(i_(t + 1)).
2. Their weights are strictly increasing:
   weight(i_1) < weight(i_2) < ... < weight(i_k).

Touching shifted copies are allowed. The empty chain is allowed and has weight 0.

Return the maximum total weight of any chain. If all weights are negative, return 0.

Input size limits:
- 0 <= n <= 1500.
- left, right, shift are integers in [-1000000000, 1000000000].
- weight is an integer in [-1000, 1000].
- The solution must handle the largest inputs in about one second.

Worked example:
intervals = [(0, 5, 1, 0), (10, 15, 2, 0), (20, 25, 3, 0), (1, 2, 100, 100)]
The shifted copies are [0, 5], [10, 15], [20, 25], and [101, 102].
The chain using all four intervals has weights 1 < 2 < 3 < 100 and total weight 106.
Return 106.
'''

ENTRY = "longest_weighted_chain_in_shifted_interval_graph"

def brute(intervals):
    copies = [(left + shift, right + shift, weight) for left, right, weight, shift in intervals]
    n = len(copies)
    best = 0
    for mask in range(1, 1 << n):
        items = [copies[i] for i in range(n) if (mask >> i) & 1]
        items.sort(key=lambda item: (item[0], item[1]))
        ok = True
        for a, b in zip(items, items[1:]):
            if a[1] > b[0]:
                ok = False
                break
            if a[2] >= b[2]:
                ok = False
                break
        if ok:
            total = sum(item[2] for item in items)
            if total > best:
                best = total
    return best

def gen_small(rng):
    cases = [
        [],
        [(0, 10, 5, 0)],
        [(0, 10, -5, 0)],
        [(0, 10, 5, 0), (0, 10, 7, 0)],
        [(0, 10, 5, 0), (10, 20, 5, 0)],
        [(0, 10, 5, 0), (10, 20, 6, 0)],
        [(0, 10, 5, 0), (10, 20, 5, 0), (20, 30, 6, 0)],
        [(0, 10, 1, 100), (0, 10, 2, 100)],
        [(0, 10, 1, 0), (5, 15, 2, 0)],
        [(0, 10, 1, 0), (10, 20, 2, 0), (20, 30, 3, 0)],
        [(0, 10, 3, 0), (10, 20, 2, 0), (20, 30, 1, 0)],
        [(0, 10, 1, 0), (5, 15, 2, 0), (10, 20, 3, 0)],
        [(0, 10, 1, 100), (0, 10, 2, 0)],
        [(0, 10, 2, 0), (0, 10, 1, 100)],
        [(0, 10, 1, 100), (0, 10, 2, 0), (0, 10, 3, 200)],
        [(-1000000000, 1000000000, 1000, 1000000000)],
        [(-1000000000, -1000000000, 1000, -1000000000), (1000000000, 1000000000, 1000, 1000000000)],
        [(0, 0, 1000, 0), (1, 1, 1000, 0)],
        [(0, 0, 1000, 0), (1, 1, 1001, 0)],
    ]
    for _ in range(15):
        n = rng.randint(0, 7)
        intervals = []
        for _ in range(n):
            left = rng.randint(-5, 5)
            right = left + rng.randint(0, 5)
            weight = rng.randint(-3, 5)
            shift = rng.randint(-10, 10)
            intervals.append((left, right, weight, shift))
        cases.append(intervals)
    return [(case,) for case in cases]

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 1500
        intervals = []
        for _ in range(n):
            left = rng.randint(-1000000, 1000000)
            right = left + rng.randint(0, 1000)
            weight = rng.randint(-100, 100)
            shift = rng.randint(-1000000, 1000000)
            intervals.append((left, right, weight, shift))
        cases.append(intervals)
    return [(case,) for case in cases]
