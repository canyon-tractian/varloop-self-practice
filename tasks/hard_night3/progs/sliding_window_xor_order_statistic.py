import random

SPEC = '''
sliding_window_xor_order_statistic(A, w, k)

A is a list of n nonnegative integers. w is an integer window size. k is a 1-based order-statistic index.

For every contiguous window A[i:i+w], compute the XOR of its elements. Collect those window XORs. Return the kth smallest window XOR value, 1-based.

Rules:
- If A is empty, w < 1, k < 1, w > n, or k > n - w + 1, return -1.
- Otherwise return an integer.
- Input limits: 1 <= n <= 220000, 1 <= w <= 1200, 1 <= k <= n - w + 1, and 0 <= A[i] < 2^20.
- The solution must handle the largest sizes in about a second.

Worked example:
sliding_window_xor_order_statistic([1, 2, 3, 4], 2, 2)
Windows: [1,2] -> 3, [2,3] -> 1, [3,4] -> 7.
Sorted window XORs: [1, 3, 7]. The 2nd smallest is 3.
Return value: 3
'''

ENTRY = "sliding_window_xor_order_statistic"

def brute(A, w, k):
    n = len(A)
    if n == 0 or w < 1 or k < 1:
        return -1
    if w > n:
        return -1
    m = n - w + 1
    if k > m:
        return -1
    vals = []
    for i in range(m):
        x = 0
        for j in range(i, i + w):
            x ^= A[j]
        vals.append(x)
    vals.sort()
    return vals[k - 1]

def gen_small(rng):
    cases = [
        ([], 1, 1),
        ([5], 1, 1),
        ([5], 2, 1),
        ([1, 2, 3], 2, 1),
        ([1, 2, 3], 2, 2),
        ([1, 2, 3], 2, 3),
        ([7, 7, 7, 7], 2, 2),
        ([0, 0, 0], 3, 1),
        ([1, 2, 3, 4, 5], 3, 2),
        ([10, 20, 30, 40, 50], 2, 3),
        ([1, 1, 1, 1, 1], 2, 3),
        ([5, 5, 5], 1, 2),
        ([2**31 - 1, 2**31 - 1, 0], 2, 1),
        ([3, 1, 4, 1, 5, 9], 4, 2),
        ([2, 4, 6, 8, 10], 5, 1),
        ([9, 8, 7, 6], 1, 4),
        ([4, 4, 4, 4, 4, 4], 3, 3),
        ([1, 3, 5, 7, 9, 11], 2, 5),
        ([6, 2, 8, 4, 0], 2, 4),
        ([12, 34, 56, 78], 2, 2),
    ]
    for _ in range(20):
        n = rng.randint(1, 8)
        w = rng.randint(1, n)
        k = rng.randint(1, n - w + 1)
        A = [rng.randint(0, 7) for _ in range(n)]
        cases.append((A, w, k))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 220000
        w = 1200
        m = n - w + 1
        k = rng.randint(1, m)
        A = [rng.randint(0, (1 << 20) - 1) for _ in range(n)]
        cases.append((A, w, k))
    return cases
