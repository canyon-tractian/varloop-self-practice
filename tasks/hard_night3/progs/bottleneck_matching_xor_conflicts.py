import itertools

SPEC = '''
bottleneck_matching_xor_conflicts(left, right, cost)

Given two lists left and right of n nonnegative integers and an n x n list cost of nonnegative integers. Pair left index i with right index j. The pair is xor-conflicting iff (left[i] ^ right[j]) is odd; otherwise it is allowed. A perfect matching is a permutation p of range(n) such that every paired pair (i, p[i]) is allowed. The bottleneck of a matching is max_i cost[i][p[i]]. Return a tuple (bottleneck, matching), where matching is a list of length n with matching[i] = p[i], minimizing the bottleneck over all perfect matchings. If several matchings attain the minimum bottleneck, return any one of them. If no perfect matching exists, return (None, []). For n = 0, return (0, []).

Rules:
- left and right have the same length n.
- 0 <= n <= 120.
- left[i] and right[j] are integers with 0 <= x < 2^31.
- cost[i][j] are integers with 0 <= c <= 10^9.
- The largest allowed inputs must be solved in about a second.

Worked example:
left = [1, 2]
right = [3, 4]
cost = [[5, 1], [2, 3]]

Pair (0, 1) has xor 1 ^ 4 = 5, which is odd, so it is forbidden. Pair (1, 0) has xor 2 ^ 3 = 1, which is odd, so it is forbidden. The only allowed perfect matching is p = [0, 1], with bottleneck max(cost[0][0], cost[1][1]) = max(5, 3) = 5. Return (5, [0, 1]).
'''

ENTRY = "bottleneck_matching_xor_conflicts"

def brute(left, right, cost):
    n = len(left)
    if n == 0:
        return (0, [])

    best = None
    best_p = None
    for p in itertools.permutations(range(n)):
        ok = True
        bottleneck = 0
        for i in range(n):
            j = p[i]
            if ((left[i] ^ right[j]) & 1) != 0:
                ok = False
                break
            c = cost[i][j]
            if c > bottleneck:
                bottleneck = c
        if ok:
            if best is None or bottleneck < best:
                best = bottleneck
                best_p = list(p)

    if best is None:
        return (None, [])
    return (best, best_p)

def gen_small(rng):
    tuples = [
        ([], [], []),
        ([5], [7], [[3]]),
        ([1], [2], [[4]]),
        ([0, 0], [0, 0], [[1, 2], [3, 4]]),
        ([1, 1], [1, 1], [[2, 2], [2, 2]]),
        ([2**31 - 1, 0], [2**31 - 1, 0], [[10**9, 0], [0, 10**9]]),
        ([3, 5, 7], [1, 2, 3], [[9, 8, 7], [6, 5, 4], [3, 2, 1]]),
        ([0, 1, 2, 3], [3, 2, 1, 0], [[4, 3, 2, 1], [1, 2, 3, 4], [2, 1, 4, 3], [3, 4, 1, 2]]),
    ]
    while len(tuples) < 30:
        n = rng.choice([0, 1, 2, 3, 4, 5])
        left = [rng.randint(0, 7) for _ in range(n)]
        right = [rng.randint(0, 7) for _ in range(n)]
        cost = [[rng.randint(0, 10) for _ in range(n)] for _ in range(n)]
        tuples.append((left, right, cost))
    return tuples

def gen_large(rng):
    out = []
    for _ in range(3):
        n = 120
        left = [rng.randint(0, 2**31 - 1) for _ in range(n)]
        right = [rng.randint(0, 2**31 - 1) for _ in range(n)]
        cost = [[rng.randint(0, 10**9) for _ in range(n)] for _ in range(n)]
        out.append((left, right, cost))
    return out
