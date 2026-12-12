SPEC = '''
convex_hull_trick_dp_for_two_sequence_segmentation(a, b, cuts)

You are given two nonnegative integer arrays a and b of the same length n, and a sorted list cuts of indices in [0, n] that includes both 0 and n. Choose an increasing sequence of indices from cuts, starting with 0 and ending with n, as segment boundaries. The cost of a segment from boundary p to boundary e is (e - p) * b[p] + a[p]. The total cost is the sum of segment costs. Return the minimum possible total cost as an integer.

Rules:
- a and b have length n.
- cuts is sorted, has no duplicates, contains 0 and n, and every element is in [0, n].
- Segment boundaries must be chosen from cuts and must be increasing.
- The answer is always a nonnegative integer.
- Sizes: 0 <= n <= 20000, 0 <= a[i], b[i] <= 10^9. The solution must handle the largest sizes in about one second.

Worked example:
a = [5, 1, 2]
b = [3, 4, 6]
cuts = [0, 1, 2, 3]
Return 14.
'''

ENTRY = "convex_hull_trick_dp_for_two_sequence_segmentation"

def brute(a, b, cuts):
    k = len(cuts)
    dp = [None] * k
    dp[0] = 0
    for j in range(1, k):
        e = cuts[j]
        best = None
        for i in range(j):
            p = cuts[i]
            val = dp[i] + (e - p) * b[p] + a[p]
            if best is None or val < best:
                best = val
        dp[j] = best
    return dp[-1]

def gen_small(rng):
    cases = [
        ([], [], [0]),
        ([7], [2], [0, 1]),
        ([0, 0, 0], [0, 0, 0], [0, 1, 2, 3]),
        ([10**9, 10**9], [10**9, 10**9], [0, 1, 2]),
        ([1, 2, 3, 4], [4, 3, 2, 1], [0, 2, 4]),
        ([5, 1, 2], [3, 4, 6], [0, 1, 2, 3]),
        ([3, 0, 5], [1, 9, 2], [0, 1, 3]),
        ([2, 2, 2, 2], [1, 1, 1, 1], [0, 1, 2, 3, 4]),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 5)
        a = [rng.randint(0, 20) for _ in range(n)]
        b = [rng.randint(0, 20) for _ in range(n)]
        if n == 0:
            cuts = [0]
        else:
            cuts = sorted(set([0, n] + [rng.randint(0, n) for _ in range(rng.randint(0, n))]))
            cuts = sorted(set([0, n] + cuts))
        cases.append((a, b, cuts))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 20000
        a = [rng.randint(0, 10**9) for _ in range(n)]
        b = [rng.randint(0, 10**9) for _ in range(n)]
        cuts = list(range(n + 1))
        cases.append((a, b, cuts))
    return cases
