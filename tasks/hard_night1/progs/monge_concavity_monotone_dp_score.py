SPEC = '''
Task: monge_concavity_monotone_dp_score(a, k)

Given a list a of n integers and an integer k, partition a into exactly k nonempty contiguous segments. The score of a segment a[l:r] is:

    sum(a[l:r]) - (r - l) ** 2

Return the maximum possible sum of the k segment scores.

Rules:
- 0 <= n <= 8000
- 0 <= k <= n
- k <= 120
- every value in a is an integer in [-10^9, 10^9]
- for n = 0, k must be 0 and the answer is 0
- inputs are always valid
- the solution must handle the largest sizes in about one second

Worked example:
    a = [1, 2, 3]
    k = 2
    answer = 1
'''

ENTRY = "monge_concavity_monotone_dp_score"

def brute(a, k):
    n = len(a)
    if k < 0 or k > n:
        return None
    if n == 0:
        return 0
    prefix = [0] * (n + 1)
    for i, x in enumerate(a):
        prefix[i + 1] = prefix[i] + x
    NEG = -10 ** 18
    dp = [[NEG] * (k + 1) for _ in range(n + 1)]
    dp[0][0] = 0
    for i in range(1, n + 1):
        for j in range(1, min(k, i) + 1):
            best = NEG
            for p in range(0, i):
                prev = dp[p][j - 1]
                if prev == NEG:
                    continue
                length = i - p
                value = prev + (prefix[i] - prefix[p]) - length * length
                if value > best:
                    best = value
            dp[i][j] = best
    return dp[n][k]

def gen_small(rng):
    tuples = [
        ([], 0),
        ([0], 1),
        ([7], 1),
        ([1, 2], 1),
        ([1, 2], 2),
        ([3, -1, 4], 1),
        ([3, -1, 4], 2),
        ([3, -1, 4], 3),
        ([10, -10, 10], 2),
        ([5, 5, 5, 5], 2),
        ([5, 5, 5, 5], 4),
        ([-100, 100, -100, 100], 2),
        ([100, -100, 100, -100], 4),
        ([1, 2, 3, 4, 5], 2),
        ([1, 2, 3, 4, 5], 3),
        ([1, 2, 3, 4, 5], 5),
        ([9, 8, 7, 6, 5, 4], 3),
        ([2, 4, 6, 8, 10], 2),
        ([2, 4, 6, 8, 10], 5),
        ([-5, -5, -5], 2),
        ([-5, -5, -5], 3),
        ([0, 0, 0, 0, 0], 2),
        ([1, -1, 1, -1, 1], 3),
        ([1000, -1000, 1000], 2),
        ([7, 7, 7, 7, 7, 7], 3),
        ([-1, -2, -3, -4, -5], 2),
        ([4, 3, 2, 1], 4),
        ([4, 3, 2, 1], 1),
        ([2, 2, 1, 1, 2], 3),
    ]
    while len(tuples) < 30:
        n = rng.randint(0, 7)
        k = rng.randint(0, n)
        a = [rng.randint(-20, 20) for _ in range(n)]
        tuples.append((a, k))
    return tuples

def gen_large(rng):
    return [
        ([rng.randint(-500, 500) for _ in range(8000)], 120),
        ([rng.randint(-1000, 1000) for _ in range(8000)], 120),
        ([rng.randint(-50, 50) for _ in range(8000)], 120),
    ]
