import random

SPEC = '''
sliding_window_xor_quantile_budget(a, k, threshold)

You are given a list `a` of integers, a window size `k >= 1`, and an integer `threshold`.
Consider every contiguous window `w = a[i:i+k]` with `0 <= i <= len(a)-k`.
For a window `w`, compute the prefix XORs:
    p_1 = w_1
    p_j = p_{j-1} XOR w_j   for j = 2..k
The xor-prefix median of the window is the lower median of `p_1, ..., p_k`:
    sort the p_j values and take index `(k-1)//2` (0-based).
Count windows whose xor-prefix median is strictly greater than `threshold`.
Return that count as an integer. If `k > len(a)`, return 0.

Input limits: `0 <= len(a) <= 120000`, `1 <= k <= 1000`, `a[i]` and `threshold` are integers.
The solution must handle the largest sizes in about one second.

Worked example:
    a = [1, 2, 3]
    k = 2
    threshold = 0
    Window [1, 2]: prefix XORs are [1, 3], lower median is 1, which is > 0.
    Window [2, 3]: prefix XORs are [2, 1], lower median is 1, which is > 0.
    Return 2.
'''

ENTRY = "sliding_window_xor_quantile_budget"

def brute(a, k, threshold):
    n = len(a)
    if k <= 0 or k > n:
        return 0
    count = 0
    for i in range(0, n - k + 1):
        p = []
        x = 0
        for j in range(k):
            x ^= a[i + j]
            p.append(x)
        p.sort()
        med = p[(k - 1) // 2]
        if med > threshold:
            count += 1
    return count

def gen_small(rng):
    cases = [
        ([], 1, 0),
        ([], 5, 10),
        ([5], 1, 4),
        ([5], 1, 5),
        ([5], 1, 6),
        ([5], 2, 0),
        ([1, 2], 2, 0),
        ([1, 2], 2, 1),
        ([1, 2], 2, 2),
        ([1, 2, 3, 4], 4, 0),
        ([1, 2, 3, 4], 4, 2),
        ([7, 7, 7], 3, 6),
        ([7, 7, 7], 3, 7),
        ([0, 0, 0, 0], 2, -1),
        ([10**9, 10**9], 2, 10**9),
        ([1, 2, 3, 4, 5], 3, 3),
        ([8, 4, 2, 1], 4, 3),
        ([5, 1, 9, 2, 6], 5, 5),
        ([3, 3, 3, 3, 3, 3], 6, 3),
        ([2, 4, 6, 8, 10], 2, 5),
    ]
    while len(cases) < 25:
        n = rng.randint(0, 8)
        k = rng.randint(1, 4)
        a = [rng.randint(-5, 20) for _ in range(n)]
        t = rng.randint(-5, 20)
        cases.append((a, k, t))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 120000
        k = 1000
        a = [rng.randint(0, 10**9) for _ in range(n)]
        t = rng.randint(0, 10**9)
        cases.append((a, k, t))
    return cases
