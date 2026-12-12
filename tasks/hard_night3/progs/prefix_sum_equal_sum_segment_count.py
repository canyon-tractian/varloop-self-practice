import random

SPEC = '''prefix_sum_equal_sum_segment_count(a, m, B):
Given a nonempty? no: possibly empty integer array a, an integer modulus m >= 2, and an integer bound B >= 0, count ordered pairs of disjoint adjacent nonempty segments.

Define prefix sums P[0]=0 and P[t]=P[t-1]+a[t-1] for 1 <= t <= n.
Define prefix xors X[0]=0 and X[t]=X[t-1]^a[t-1] for 1 <= t <= n.

An ordered pair of adjacent segments is determined by 0 <= i < j < k <= n and consists of the left segment a[i:j] and the right segment a[j:k].
It is valid iff:
1. sum(a[i:j]) == P[j]-P[i] and sum(a[j:k]) == P[k]-P[j] are congruent modulo m;
2. the prefix xor at the end of the right segment, X[k], is at most B.

Return the number of valid triples (i, j, k).

Input limits: n <= 3000, 0 <= a[t] < 2^32, m >= 2, B >= 0.
Example: a=[1,2,3], m=2, B=100. P=[0,1,3,6], X=[0,1,3,0]. Valid triples are (0,1,3) and (0,2,3), so the return value is 2.'''

ENTRY = "prefix_sum_equal_sum_segment_count"

def brute(a, m, B):
    n = len(a)
    P = [0] * (n + 1)
    X = [0] * (n + 1)
    for t in range(1, n + 1):
        P[t] = P[t - 1] + a[t - 1]
        X[t] = X[t - 1] ^ a[t - 1]
    ans = 0
    for i in range(n):
        for j in range(i + 1, n):
            left_sum = P[j] - P[i]
            for k in range(j + 1, n + 1):
                right_sum = P[k] - P[j]
                if left_sum % m == right_sum % m and X[k] <= B:
                    ans += 1
    return ans

def gen_small(rng):
    cases = [
        ([], 2, 0),
        ([0], 2, 0),
        ([5], 3, 10),
        ([1, 2], 2, 100),
        ([1, 2, 3], 2, 100),
        ([0, 0, 0], 5, 0),
        ([7, 7], 2, 0),
        ([1, 1, 1, 1], 2, 0),
        ([3, 1, 4, 1, 5], 7, 3),
        ([2, 2, 2], 4, 1),
        ([9, 8, 7, 6], 3, 100),
        ([5, 5, 5, 5], 2, 0),
        ([1, 2, 3, 4], 5, 7),
        ([4, 4, 4], 2, 4),
        ([6, 1, 6, 1], 3, 2),
        ([2, 4, 6, 8], 5, 10),
        ([1, 1, 2, 2], 4, 3),
        ([8, 7, 6, 5, 4], 9, 20),
        ([3, 3, 3, 3, 3], 2, 0),
        ([5, 1, 5, 1, 5], 4, 5),
        ([2, 2, 4, 4], 3, 6),
        ([1, 3, 5, 7, 9], 6, 8),
        ([10, 20, 30], 7, 15),
        ([1, 2, 4, 8, 16], 5, 100),
        ([7, 7, 7, 7, 7], 3, 0),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 4)
        a = [rng.randint(0, 15) for _ in range(n)]
        m = rng.randint(2, 6)
        B = rng.randint(0, 20)
        cases.append((a, m, B))
    return cases[:30]

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 3000
        a = [rng.getrandbits(32) for _ in range(n)]
        m = 1000000007
        B = (1 << 32) - 1
        cases.append((a, m, B))
    return cases
