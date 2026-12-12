SPEC = '''
Weighted interval stabbing bouquet min cover.

Signature:
weighted_interval_stabbing_bouquet_min_cover(intervals, point_weights)

Input:
- intervals is a list of inclusive integer intervals [left, right].
- point_weights is a list of nonnegative integers. Position i is available as a test point with weight point_weights[i].
- 0 <= left <= right < len(point_weights).
- Parity is the parity of the integer position: even positions have even parity, odd positions have odd parity.

Task:
- Choose a set S of integer test positions 0 .. len(point_weights)-1.
- Every interval [left, right] must contain at least two chosen positions whose parities are bounded as one even and one odd: at least one chosen even position in [left, right] and at least one chosen odd position in [left, right].
- Minimize the sum of point_weights[i] for i in S.
- Among all minimum-weight feasible sets, return the lexicographically smallest sorted list of chosen positions. Lexicographic comparison is by tuple comparison of the sorted lists; a shorter list that is a prefix of a longer list is smaller.

Return value:
- A tuple (minimum_weight, chosen_positions), where chosen_positions is a sorted list of integer positions.
- If intervals is empty, return (0, []).
- If no feasible set exists, return (None, []).

Limits:
- len(intervals) <= 150.
- len(point_weights) <= 180.
- Weights are integers from 0 to 100.
- The solution must handle the largest sizes in about one second.

Worked example:
intervals = [[0, 3], [1, 2]]
point_weights = [5, 1, 4, 2]
The interval [1, 2] can only be satisfied by choosing position 1 (odd, weight 1) and position 2 (even, weight 4). That also satisfies [0, 3].
Return: (5, [1, 2])
'''

ENTRY = "weighted_interval_stabbing_bouquet_min_cover"


def brute(intervals, point_weights):
    n = len(point_weights)
    best = None
    for mask in range(0, 1 << n):
        chosen = []
        weight = 0
        for i in range(n):
            if (mask >> i) & 1:
                chosen.append(i)
                weight += point_weights[i]
        ok = True
        for interval in intervals:
            left = interval[0]
            right = interval[1]
            has_even = False
            has_odd = False
            for p in chosen:
                if left <= p <= right:
                    if p % 2 == 0:
                        has_even = True
                    else:
                        has_odd = True
            if not (has_even and has_odd):
                ok = False
                break
        if not ok:
            continue
        key = (weight, tuple(chosen))
        if best is None or key < best:
            best = key
    if best is None:
        return (None, [])
    return (best[0], list(best[1]))


def gen_small(rng):
    return [
        ([], []),
        ([], [3, 4]),
        ([[0, 0]], [5]),
        ([[0, 1]], [5, 1]),
        ([[0, 2]], [9, 1, 8]),
        ([[1, 2]], [100, 1, 4]),
        ([[0, 3], [1, 2]], [5, 1, 4, 2]),
        ([[0, 4]], [1, 1, 1, 1, 1]),
        ([[0, 2]], [2, 2, 2]),
        ([[0, 3]], [3, 3, 3, 3]),
        ([[0, 1]], [100, 0]),
        ([[0, 1]], [0, 0]),
        ([[0, 5]], [7, 2, 6, 3, 5, 4]),
        ([[0, 1], [2, 3]], [1, 1, 1, 1]),
        ([[0, 3], [1, 2]], [9, 9, 9, 9]),
        ([[1, 1]], [0, 5]),
        ([[2, 2]], [0, 0, 7]),
        ([[0, 2]], [0, 100, 0]),
        ([[0, 3]], [0, 0, 0, 0]),
        ([[0, 4]], [5, 1, 5, 1, 5]),
        ([[1, 4]], [9, 1, 9, 1, 9]),
        ([[0, 6]], [1, 2, 3, 4, 5, 6, 7]),
        ([[0, 7]], [8, 7, 6, 5, 4, 3, 2, 1]),
        ([[0, 8]], [1, 9, 2, 9, 3, 9, 4, 9, 5]),
        ([[0, 9]], [9, 1, 9, 1, 9, 1, 9, 1, 9, 1]),
        ([[0, 10]], [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]),
        ([[0, 1]], [0, 0]),
        ([[0, 2]], [0, 0, 0]),
        ([[0, 3]], [0, 0, 0, 0]),
        ([[0, 4]], [0, 0, 0, 0, 0]),
    ]


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 180
        point_weights = [rng.randint(0, 100) for _ in range(n)]
        intervals = []
        for _ in range(150):
            right = rng.randint(1, n - 1)
            intervals.append([0, right])
        cases.append((intervals, point_weights))
    return cases
