SPEC = '''
noncrossing_xor_matching_weight_v2(weights, values)

You are given two equal-length lists weights and values of nonnegative integers.
The endpoints are indexed 0..n-1 on a line. A matching pairs endpoints (i, j) with i < j.
A matching is noncrossing when no two pairs (i, j) and (k, l) with i < k satisfy i < k < j < l.
Nested intervals are allowed.

If n is odd, return None. Otherwise return a tuple (total_cost, secondary, pairs):
- cost of a pair (i, j) is the XOR of values[i], values[i+1], ..., values[j] inclusive.
- total_cost is the sum of pair costs.
- secondary is the tuple (sum of weights[i] * weights[j] over pairs, sum of (j - i) over pairs).
- pairs is the list of chosen pairs, sorted by left endpoint.
The objective is lexicographic: minimize total_cost, then minimize secondary.

Limits: n is at most 400. weights are at most 999. values are at most 2**31 - 1.
The largest inputs must be solved in about one second.

Worked example:
weights = [1, 2, 3, 4]
values = [1, 2, 3, 4]
returns (5, (10, 4), [(0, 3), (1, 2)])
'''

ENTRY = "noncrossing_xor_matching_weight_v2"


def brute(weights, values):
    n = len(weights)
    if len(values) != n:
        raise ValueError("weights and values must have the same length")
    if n % 2:
        return None

    def xor_range(a, b):
        x = 0
        for t in range(a, b + 1):
            x ^= values[t]
        return x

    def rec(indices):
        if not indices:
            return (0, (0, 0), [])
        i = indices[0]
        best = None
        for k in range(1, len(indices)):
            j = indices[k]
            left = indices[1:k]
            right = indices[k + 1:]
            left_res = rec(left)
            right_res = rec(right)
            cost = xor_range(i, j) + left_res[0] + right_res[0]
            sec = (
                weights[i] * weights[j] + left_res[1][0] + right_res[1][0],
                (j - i) + left_res[1][1] + right_res[1][1],
            )
            cand = (cost, sec, [(i, j)] + left_res[2] + right_res[2])
            if best is None or cand[:2] < best[:2]:
                best = cand
        return best

    return rec(list(range(n)))


def gen_small(rng):
    tuples = [
        ([], []),
        ([9], [9]),
        ([1, 2], [3, 4]),
        ([0, 0, 0, 0], [0, 0, 0, 0]),
        ([1, 1, 1, 1], [1, 1, 1, 1]),
        ([5, 5, 5, 5], [7, 7, 7, 7]),
        ([0, 10, 20, 30], [1, 2, 4, 8]),
        ([100, 200, 300, 400], [2**31 - 1, 2**31 - 2, 2**31 - 3, 2**31 - 4]),
        ([1, 2, 3, 4, 5, 6], [6, 5, 4, 3, 2, 1]),
        ([2, 4, 6, 8, 10, 12], [1, 2, 3, 4, 5, 6]),
        ([3, 1, 4, 1, 5, 9], [2, 7, 1, 8, 2, 6]),
        ([7, 7, 7, 7, 7, 7], [3, 3, 3, 3, 3, 3]),
        ([1, 2, 3, 4, 5, 6, 7, 8], [8, 7, 6, 5, 4, 3, 2, 1]),
        ([0, 1, 0, 1, 0, 1, 0, 1], [9, 8, 7, 6, 5, 4, 3, 2]),
    ]
    for _ in range(22):
        n = rng.choice([0, 2, 4, 6, 8])
        weights = [rng.randint(0, 5) for _ in range(n)]
        values = [rng.randint(0, 15) for _ in range(n)]
        tuples.append((weights, values))
    return tuples


def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 400
        weights = [rng.randint(0, 999) for _ in range(n)]
        values = [rng.randint(0, 2**31 - 1) for _ in range(n)]
        tuples.append((weights, values))
    return tuples
