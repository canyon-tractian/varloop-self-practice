SPEC = '''signed_prefix_xor_balance_region_partition(a, T): Given an integer array a of length n and a nonnegative integer threshold T, insert cuts between consecutive elements to partition a into one or more contiguous segments. For a segment s = (s_1, ..., s_m), define prefix XORs p_i = s_1 xor s_2 xor ... xor s_i for i = 1..m. The signed prefix-xor balance of the segment is sum_{i=1}^m p_i; prefix XORs are nonnegative integers, and the sign of the original array elements does not change this sum. A partition is valid iff every segment's balance is at most T. Return the minimum number of cuts, i.e. the minimum number of segments minus one. Return -1 if no valid partition exists. Input limits: 0 <= n <= 20000, 0 <= a_i < 2^20, 0 <= T <= 10^9. The solution must handle the largest sizes in about a second. Worked example: a = [6, 1, 1], T = 6. The whole array has prefix XORs 6, 7, 6 and balance 19 > 6. Partitioning as [6], [1, 1] gives balances 6 and 1 + 0 = 1, so the minimum number of cuts is 1.'''
ENTRY = "signed_prefix_xor_balance_region_partition"

def brute(a, T):
    n = len(a)
    INF = 10 ** 18
    dp = [INF] * (n + 1)
    dp[0] = 0
    for i in range(1, n + 1):
        best = INF
        for j in range(i):
            p = 0
            s = 0
            for k in range(j, i):
                p ^= a[k]
                s += p
                if s > T:
                    break
            if s <= T:
                cand = dp[j] + (0 if j == 0 else 1)
                if cand < best:
                    best = cand
        dp[i] = best
    return -1 if dp[n] == INF else dp[n]

def gen_small(rng):
    cases = [
        ([], 0),
        ([], 10),
        ([0], 0),
        ([0], 5),
        ([5], 5),
        ([5], 4),
        ([7, 1], 6),
        ([6, 1, 1], 6),
        ([2, 3, 1], 4),
        ([1, 1, 1], 1),
        ([1, 1, 1], 2),
        ([3, 5, 1], 5),
        ([8, 8, 8], 8),
        ([15, 1, 1, 1], 15),
        ([7, 8, 9], 15),
        ([4, 4, 4, 4], 4),
        ([2, 2, 2, 2, 2], 2),
        ([9, 9, 9, 9, 9, 9], 9),
        ([0, 0, 0], 0),
        ([3, 0, 3], 3),
    ]
    for _ in range(12):
        n = rng.randint(0, 7)
        a = [rng.randint(0, 15) for _ in range(n)]
        T = rng.randint(0, 20)
        cases.append((a, T))
    return cases

def gen_large(rng):
    cases = []
    for T in (1_000_000, 2_000_000, 5_000_000):
        n = 20000
        a = [rng.randint(0, (1 << 20) - 1) for _ in range(n)]
        cases.append((a, T))
    return cases
