import math

SPEC = '''
rolling_gcd_xor_window_rank_count(arr, k, gcd_threshold, xor_threshold)

Return a list of integers. For every contiguous window arr[i:i+k] with 0 <= i <= len(arr)-k, count the unordered pairs of elements (a, b) inside that window such that gcd(a, b) >= gcd_threshold and (a xor b) >= xor_threshold. Return one count per window, in left-to-right order.

Rules:
- arr is a list of positive integers.
- k is a positive integer. If k < 1 or k > len(arr), return [].
- In every test input, gcd_threshold = 1 and xor_threshold = 1.
- gcd is the usual greatest common divisor; xor is bitwise xor.
- Input limits: len(arr) up to 200000, k up to 100, values up to 10**9. A solution must handle the largest inputs in about one second.

Worked example:
rolling_gcd_xor_window_rank_count([3, 3, 5], 2, 1, 1)
-> [0, 1]
The window [3, 3] has one pair whose xor is 0, so it does not pass. The window [3, 5] has one pair whose gcd is 1 and xor is 6, so it passes.
'''

ENTRY = "rolling_gcd_xor_window_rank_count"

def brute(arr, k, gcd_threshold, xor_threshold):
    n = len(arr)
    if k < 1 or k > n:
        return []
    out = []
    for i in range(0, n - k + 1):
        w = arr[i:i + k]
        count = 0
        for a in range(k):
            for b in range(a + 1, k):
                x = w[a]
                y = w[b]
                if math.gcd(x, y) >= gcd_threshold and ((x ^ y) >= xor_threshold):
                    count += 1
        out.append(count)
    return out

def gen_small(rng):
    return [
        ([], 1, 1, 1),
        ([], 5, 1, 1),
        ([5], 1, 1, 1),
        ([5], 2, 1, 1),
        ([5], 0, 1, 1),
        ([7, 7], 2, 1, 1),
        ([7, 7], 1, 1, 1),
        ([7, 7, 7], 2, 1, 1),
        ([7, 7, 8], 2, 1, 1),
        ([2, 2, 3], 2, 1, 1),
        ([2, 2, 4], 3, 1, 1),
        ([2, 4, 8], 3, 1, 1),
        ([3, 3, 5], 2, 1, 1),
        ([1, 2, 3, 4], 2, 1, 1),
        ([1, 2, 3, 4], 3, 1, 1),
        ([5, 5, 5, 5], 3, 1, 1),
        ([9, 9, 9, 9, 9], 4, 1, 1),
        ([10**9 + 7, 10**9 + 7], 2, 1, 1),
        ([10**9 + 7, 10**9 + 8], 2, 1, 1),
        ([10**9 + 7, 10**9 + 7, 10**9 + 8], 2, 1, 1),
        ([6, 10], 2, 1, 1),
        ([6, 10, 15], 3, 1, 1),
        ([6, 10, 15], 2, 1, 1),
        ([12, 18], 2, 1, 1),
        ([12, 18, 24], 3, 1, 1),
        ([1, 1, 2, 2, 3], 2, 1, 1),
        ([1, 1, 2, 2, 3], 3, 1, 1),
        ([2, 3, 5, 7], 2, 1, 1),
        ([2, 3, 5, 7], 4, 1, 1),
        ([4, 4, 4, 4, 4, 4], 3, 1, 1),
    ]

def gen_large(rng):
    return [
        ([rng.randint(1, 10**9) for _ in range(200000)], 100, 1, 1),
        ([rng.randint(1, 1000) for _ in range(200000)], 100, 1, 1),
        (list(range(1, 200001)), 100, 1, 1),
    ]
