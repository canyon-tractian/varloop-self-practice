import math

SPEC = r'''
circular_substring_gcd_residue_count(a, k)

Given a cyclic integer sequence a of length n (1 <= n <= 20000) and an integer k (0 <= k <= 10^9), count pairs (i, L) where 0 <= i < n, 1 <= L <= min(k, n), and the cyclic contiguous subsequence a[i], a[i + 1], ..., a[(i + L - 1) mod n] has gcd 1. Each element a[j] is a positive integer with 1 <= a[j] <= 10000. If k <= 0, return 0. If k > n, only lengths up to n are considered. Count ordered start positions and lengths separately; do not deduplicate equal value sequences.

Return an integer: the number of such pairs.

Input size limits: n up to 20000, k up to 10^9, and a[j] up to 10000. A correct solution must handle the largest inputs in about a second.

Worked example: circular_substring_gcd_residue_count([2, 4, 3], 2) returns 5. The counted pairs are (0, 1), (1, 1), (1, 2), (2, 1), and (2, 2); (0, 2) has gcd 2.
'''

ENTRY = "circular_substring_gcd_residue_count"

def brute(a, k):
    n = len(a)
    if k <= 0 or n == 0:
        return 0
    m = min(k, n)
    count = 0
    for i in range(n):
        for length in range(1, m + 1):
            g = 0
            for j in range(length):
                g = math.gcd(g, a[(i + j) % n])
                if g == 1:
                    break
            if g == 1:
                count += 1
    return count

def gen_small(rng):
    tuples = [
        ([1], 1),
        ([1], 0),
        ([1], 5),
        ([7], 3),
        ([3], 100),
        ([2, 4], 2),
        ([2, 4], 10),
        ([2, 4, 3], 2),
        ([6, 10, 15], 2),
        ([6, 10, 15], 3),
        ([9, 15, 21], 2),
        ([4, 6, 10], 3),
        ([2, 3, 5], 1),
        ([2, 3, 5], 2),
        ([2, 3, 5], 3),
        ([8, 12, 18], 2),
        ([1, 2, 3, 4], 4),
        ([5, 5, 5], 3),
        ([2, 2, 3], 2),
        ([3, 2, 2], 2),
    ]
    for _ in range(14):
        n = rng.randint(1, 4)
        a = [rng.randint(1, 6) for _ in range(n)]
        k = rng.randint(0, 5)
        tuples.append((a, k))
    return tuples

def gen_large(rng):
    return [
        ([rng.randint(1, 10000) for _ in range(20000)], 20000),
        ([rng.randint(1, 10000) for _ in range(20000)], 10 ** 9),
        ([rng.randint(1, 10000) for _ in range(20000)], 20000),
    ]
