import random

SPEC = '''
window_xor_majority_front_count(a, k, threshold)

Given a list a of n integers, a window size k, and an integer threshold, count the windows a[i:i+k] for which the xor of the minority values dominates the xor of the other elements.

Definitions for a window W:
- freq(v) is the number of occurrences of v in W.
- A singleton value is v with freq(v) == 1. Let X_s be the xor of all singleton values, each once.
- Let X_n be the xor of all elements of W whose value has frequency at least 2. Equivalently, X_n is the xor over values v with freq(v) >= 2 of v when freq(v) is odd, and 0 otherwise.
- The window is counted iff X_s > X_n + threshold.

Return the number of valid windows i (0 <= i <= n - k). If n == 0, return 0.

Input limits: 0 <= n <= 200000, 1 <= k <= n when n > 0, 0 <= a[i] < 2^31, and 0 <= threshold <= 10^9. The solution must handle the largest inputs in about one second.

Worked example: window_xor_majority_front_count([1, 1, 2], 2, 1) == 1.
For [1, 1], X_s = 0 and X_n = 0, so 0 > 0 + 1 is false. For [1, 2], X_s = 1 xor 2 = 3 and X_n = 0, so 3 > 0 + 1 is true.
'''

ENTRY = "window_xor_majority_front_count"

def brute(a, k, threshold):
    n = len(a)
    if n == 0:
        return 0
    if k < 1 or k > n:
        return 0
    ans = 0
    for i in range(0, n - k + 1):
        w = a[i:i + k]
        freq = {}
        for x in w:
            freq[x] = freq.get(x, 0) + 1
        xs = 0
        xn = 0
        for v, f in freq.items():
            if f == 1:
                xs ^= v
            elif f % 2 == 1:
                xn ^= v
        if xs > xn + threshold:
            ans += 1
    return ans

def gen_small(rng):
    tuples = [
        ([], 1, 0),
        ([5], 1, 0),
        ([5], 1, 10),
        ([1, 1], 2, 0),
        ([1, 1, 2], 2, 1),
        ([1, 2], 2, 3),
        ([1, 2, 3, 4], 4, 0),
        ([7, 7, 7, 7], 4, 0),
        ([0, 0, 0, 0], 2, 0),
        ([2**31 - 1, 2**31 - 1], 2, 0),
        ([1, 2, 1, 2], 2, 0),
        ([1, 1, 1, 2], 3, 0),
        ([3, 3, 1, 1], 4, 0),
        ([5], 1, 10**9),
        ([1, 2], 2, 10**9),
        ([1, 1, 2, 2], 4, 0),
        ([9, 9, 9, 9, 9], 5, 0),
        ([1, 2, 3], 3, 0),
        ([1, 2, 3], 2, 0),
        ([4, 4, 5, 5], 2, 0),
        ([8, 8, 8, 9], 4, 0),
        ([2, 2, 2, 2, 2, 2], 6, 0),
        ([1, 2, 3, 4, 5], 5, 0),
        ([6, 6, 6, 6, 6, 6, 6], 7, 0),
        ([10, 20, 30, 40], 4, 5),
        ([1, 1, 2, 2, 3, 3], 6, 0),
    ]
    for _ in range(20):
        n = rng.randint(0, 12)
        a = [rng.randint(0, 5) for _ in range(n)]
        k = 1 if n == 0 else rng.randint(1, n)
        t = rng.randint(0, 5)
        tuples.append((a, k, t))
    return tuples

def gen_large(rng):
    out = []
    for _ in range(3):
        n = 200000
        k = 5000
        a = [rng.randint(0, 2**31 - 1) for _ in range(n)]
        t = rng.randint(0, 10**9)
        out.append((a, k, t))
    return out
