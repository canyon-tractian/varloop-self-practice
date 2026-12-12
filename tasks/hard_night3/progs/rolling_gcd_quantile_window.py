import random
import math

SPEC = '''
rolling_gcd_quantile_window(arr, w, k)

Given a list arr of positive integers, a fixed window width w, and an integer k, consider every contiguous window of length w in arr, starting at indices 0 through len(arr) - w. For each window, consider every contiguous subarray contained in that window, including subarrays of length 1. Compute the gcd of each such subarray. For each window, return the kth smallest gcd among those subarray gcds, using 1-based ordering. Return a list with one integer per window, in left-to-right order.

Rules:
- If arr is empty, return [].
- For nonempty arr, 1 <= w <= len(arr), and 1 <= k <= w * (w + 1) // 2.
- All array values are positive integers.
- gcd is the usual greatest common divisor.
- The output is a list of ints with length max(0, len(arr) - w + 1).

Input limits: len(arr) <= 1000, 1 <= w <= 200, array values <= 10^9, and k <= w * (w + 1) // 2. The solution must handle the largest sizes in about one second.

Worked example:
arr = [6, 10, 15, 30], w = 2, k = 2
- window [6, 10]: subarray gcds are [6, 10, 2], sorted [2, 6, 10], kth = 6
- window [10, 15]: subarray gcds are [10, 15, 5], sorted [5, 10, 15], kth = 10
- window [15, 30]: subarray gcds are [15, 30, 15], sorted [15, 15, 30], kth = 15
return [6, 10, 15]
'''

ENTRY = "rolling_gcd_quantile_window"

def brute(arr, w, k):
    n = len(arr)
    if n == 0:
        return []
    out = []
    for s in range(n - w + 1):
        vals = []
        for i in range(w):
            for j in range(i, w):
                g = arr[s + i]
                for t in range(i + 1, j + 1):
                    g = math.gcd(g, arr[s + t])
                vals.append(g)
        vals.sort()
        out.append(vals[k - 1])
    return out

def gen_small(rng):
    tuples = [
        ([], 1, 1),
        ([7], 1, 1),
        ([5, 5, 5], 2, 1),
        ([5, 5, 5], 2, 3),
        ([4, 4, 4], 2, 2),
        ([2, 4], 2, 3),
        ([6, 10, 15, 30], 2, 2),
        ([1, 2, 3, 4, 5], 3, 1),
        ([9, 9, 9, 9], 4, 10),
        ([12, 18, 24], 2, 2),
        ([100, 200], 2, 1),
        ([7, 7, 8], 2, 2),
        ([3, 6, 9, 12], 2, 3),
        ([10**9 + 7], 1, 1),
        ([10**9 + 9, 10**9 + 9], 2, 1),
    ]
    for _ in range(35):
        n = rng.randint(0, 5)
        if n == 0:
            tuples.append(([], 1, 1))
            continue
        w = rng.randint(1, n)
        arr = [rng.randint(1, 20) for _ in range(n)]
        max_k = w * (w + 1) // 2
        k = rng.randint(1, max_k)
        tuples.append((arr, w, k))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 1000
        w = 200
        arr = [rng.randint(1, 10**6) for _ in range(n)]
        max_k = w * (w + 1) // 2
        k = rng.randint(1, max_k)
        tuples.append((arr, w, k))
    return tuples
