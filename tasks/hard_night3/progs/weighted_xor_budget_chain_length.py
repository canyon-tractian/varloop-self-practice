SPEC = '''
weighted_xor_budget_chain_length(intervals, weights, xor_budget, shift_limit, shift_penalty)

Return the maximum net weight of a chain.

Inputs:
- intervals: list of [l, r], 0 <= l <= r <= 10^9. The intervals may be given in any order.
- weights: list of ints, same length as intervals, 0 <= weights[i] <= 15.
- xor_budget: int, 0 <= xor_budget <= 15.
- shift_limit: nonnegative int.
- shift_penalty: nonnegative int.

A chain is a sequence of distinct interval indices sorted by (l, r, original index). For consecutive selected intervals prev then cur, require r_prev <= l_cur. The shift of that step is l_cur - r_prev. If shift > shift_limit, shift_penalty is subtracted once for that step.

The xor of a chain is the bitwise xor of the weights of its selected intervals. The chain is valid only if that xor <= xor_budget. The net weight of a chain is sum(weights) - shift_penalty * (number of steps with shift > shift_limit). Return the maximum net weight over all valid chains. The empty chain has net weight 0.

Input size limits: 0 <= len(intervals) <= 2000. The solution must handle the largest sizes in about one second.

Worked example:
intervals = [[0, 5], [6, 10], [7, 20], [11, 12]]
weights = [3, 4, 2, 5]
xor_budget = 7
shift_limit = 2
shift_penalty = 3
Return 12, from the chain indices [0, 1, 3]: both shifts are 1, the weight xor is 3 ^ 4 ^ 5 = 2 <= 7, and the net weight is 3 + 4 + 5 = 12.
'''

ENTRY = "weighted_xor_budget_chain_length"

def brute(intervals, weights, xor_budget, shift_limit, shift_penalty):
    n = len(intervals)
    best = 0
    for mask in range(1, 1 << n):
        idxs = [i for i in range(n) if ((mask >> i) & 1)]
        idxs.sort(key=lambda i: (intervals[i][0], intervals[i][1], i))
        ok = True
        penalty = 0
        for j in range(1, len(idxs)):
            prev = idxs[j - 1]
            cur = idxs[j]
            r_prev = intervals[prev][1]
            l_cur = intervals[cur][0]
            if r_prev > l_cur:
                ok = False
                break
            gap = l_cur - r_prev
            if gap > shift_limit:
                penalty += shift_penalty
        if not ok:
            continue
        xor = 0
        total = 0
        for i in idxs:
            xor ^= weights[i]
            total += weights[i]
        if xor > xor_budget:
            continue
        net = total - penalty
        if net > best:
            best = net
    return best

def gen_small(rng):
    tuples = [
        ([], [], 0, 0, 0),
        ([[5, 5]], [7], 15, 0, 9),
        ([[0, 10]], [0], 0, 0, 0),
        ([[0, 1], [2, 3]], [1, 2], 3, 0, 5),
        ([[0, 10], [0, 10]], [3, 3], 15, 100, 0),
        ([[0, 5], [5, 10]], [4, 4], 0, 0, 0),
        ([[0, 5], [6, 10]], [8, 8], 0, 0, 0),
        ([[0, 5], [6, 10]], [8, 8], 0, 0, 100),
        ([[0, 5], [6, 10]], [1, 2], 3, 10, 0),
        ([[0, 5], [6, 10], [11, 20]], [1, 2, 4], 7, 0, 0),
        ([[0, 5], [6, 10], [11, 20]], [1, 2, 4], 6, 0, 0),
        ([[0, 100], [1, 2]], [5, 6], 15, 0, 0),
        ([[0, 2], [1, 3], [4, 5]], [1, 2, 3], 15, 0, 0),
        ([[0, 2], [3, 4], [5, 6]], [1, 2, 3], 15, 0, 0),
        ([[0, 2], [3, 4], [5, 6]], [1, 2, 3], 0, 0, 0),
        ([[0, 2], [3, 4], [5, 6]], [1, 2, 3], 0, 10, 0),
        ([[0, 2], [4, 5], [6, 7]], [1, 2, 3], 15, 1, 100),
        ([[0, 2], [4, 5], [6, 7]], [1, 2, 3], 15, 2, 100),
        ([[0, 2], [4, 5], [6, 7]], [1, 2, 3], 15, 1, 0),
        ([[0, 2], [4, 5], [6, 7]], [15, 15, 15], 15, 0, 0),
        ([[0, 2], [4, 5], [6, 7]], [15, 15, 14], 15, 0, 0),
    ]
    for _ in range(25):
        n = rng.randint(0, 6)
        intervals = []
        for _ in range(n):
            l = rng.randint(0, 10)
            r = l + rng.randint(0, 10)
            intervals.append([l, r])
        weights = [rng.randint(0, 15) for _ in range(n)]
        xor_budget = rng.randint(0, 15)
        shift_limit = rng.randint(0, 3)
        shift_penalty = rng.randint(0, 5)
        tuples.append((intervals, weights, xor_budget, shift_limit, shift_penalty))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 2000
        intervals = []
        for _ in range(n):
            l = rng.randint(0, 200000)
            r = l + rng.randint(0, 50)
            intervals.append([l, r])
        rng.shuffle(intervals)
        weights = [rng.randint(0, 15) for _ in range(n)]
        xor_budget = rng.randint(0, 15)
        shift_limit = rng.randint(0, 20)
        shift_penalty = rng.randint(0, 50)
        tuples.append((intervals, weights, xor_budget, shift_limit, shift_penalty))
    return tuples
