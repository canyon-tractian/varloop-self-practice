import itertools

SPEC = '''
noncrossing_xor_middleware_match(weights, intervals, interval_weights)

You are given n items at integer positions 0, 1, ..., n-1. Item i has nonnegative integer weight weights[i].
You are given n intervals intervals[j] = [l_j, r_j] with 0 <= l_j <= r_j <= n-1, and interval j has nonnegative integer weight interval_weights[j].

A matching is a bijection p from items to intervals. It is valid only if:
1. Compatibility: item i is inside interval p(i), i.e. l_{p(i)} <= i <= r_{p(i)}.
2. Noncrossing: for i < k, intervals p(i) and p(k) do not cross. If A = p(i) and B = p(k), then neither (l_A < l_B < r_A < r_B) nor (l_B < l_A < r_B < r_A) may hold.
3. The cost of pairing item i with interval j is weights[i] XOR interval_weights[j]. The total cost is the sum of pair costs.

Return a tuple (cost, matching), where matching is a list of length n with matching[i] = p(i), and cost is the minimum total cost over all valid matchings. If no valid matching exists, return (None, None).

Limits: 0 <= n <= 120. weights[i] and interval_weights[j] are nonnegative integers less than 2^31. intervals are integer intervals inside [0, n-1]. The solution must handle n = 120 in about one second.

Worked example:
weights = [1, 2]
intervals = [[0, 1], [0, 1]]
interval_weights = [3, 4]
The valid matching with minimum cost is p(0) = 1 and p(1) = 0:
cost = (1 XOR 4) + (2 XOR 3) = 5 + 1 = 6.
Return (6, [1, 0]).
'''

ENTRY = "noncrossing_xor_middleware_match"

def brute(weights, intervals, interval_weights):
    n = len(weights)
    best = None
    best_match = None
    for perm in itertools.permutations(range(n)):
        ok = True
        for i in range(n):
            l, r = intervals[perm[i]]
            if not (l <= i <= r):
                ok = False
                break
        if not ok:
            continue
        ok = True
        for i in range(n):
            li, ri = intervals[perm[i]]
            for k in range(i + 1, n):
                lj, rj = intervals[perm[k]]
                if (li < lj < ri < rj) or (lj < li < rj < ri):
                    ok = False
                    break
            if not ok:
                break
        if not ok:
            continue
        cost = 0
        for i in range(n):
            cost ^= weights[i] ^ interval_weights[perm[i]]
        if best is None or cost < best:
            best = cost
            best_match = list(perm)
    if best is None:
        return (None, None)
    return (best, best_match)

def gen_small(rng):
    cases = [
        ([], [], []),
        ([5], [[0, 0]], [7]),
        ([5], [[1, 2]], [7]),
        ([1, 2], [[0, 1], [0, 1]], [3, 4]),
        ([0, 0], [[0, 0], [1, 1]], [9, 9]),
        ([7, 7], [[0, 1], [0, 1]], [7, 7]),
        ([1, 2, 3], [[0, 2], [0, 1], [1, 2]], [1, 2, 3]),
        ([2**31 - 1, 0], [[0, 1], [0, 1]], [2**31 - 1, 0]),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 4)
        weights = [rng.randint(0, 15) for _ in range(n)]
        intervals = []
        for _ in range(n):
            if n == 0:
                l = r = 0
            else:
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
            intervals.append([l, r])
        interval_weights = [rng.randint(0, 15) for _ in range(n)]
        cases.append((weights, intervals, interval_weights))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 120
        weights = [rng.randint(0, 10**9) for _ in range(n)]
        intervals = [[0, n - 1] for _ in range(n)]
        interval_weights = [rng.randint(0, 10**9) for _ in range(n)]
        cases.append((weights, intervals, interval_weights))
    return cases
