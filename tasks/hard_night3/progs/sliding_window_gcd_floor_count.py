import math

SPEC = '''
sliding_window_gcd_floor_count(arr, k, t)

Given a list `arr` of positive integers, a window length `k`, and a threshold `t`, count how many contiguous length-`k` windows have gcd at least `t`.

Rules:
- `arr` is a list of integers, each between 1 and 10^9 inclusive.
- `k` is a positive integer between 1 and 1000.
- `t` is a positive integer between 1 and 10^9.
- If `k > len(arr)`, return 0.
- For each start index `i` from 0 through `len(arr) - k`, compute `g = gcd(arr[i], arr[i+1], ..., arr[i+k-1])` using the usual greatest-common-divisor definition.
- Count the window if `g >= t`.
- Return the total count as an integer.

Input size limits:
- `0 <= len(arr) <= 200000`
- `1 <= k <= 1000`
- `1 <= t <= 10^9`
- The solution must handle the largest sizes in about one second.

Worked example:
- `sliding_window_gcd_floor_count([6, 10, 15, 20], 2, 5)` returns `2`.
- The windows are `(6, 10)` with gcd `2`, `(10, 15)` with gcd `5`, and `(15, 20)` with gcd `5`; only the last two windows have gcd at least `5`.
'''

ENTRY = "sliding_window_gcd_floor_count"

def brute(arr, k, t):
    n = len(arr)
    if k <= 0 or k > n:
        return 0
    count = 0
    for i in range(0, n - k + 1):
        g = 0
        for x in arr[i:i + k]:
            g = math.gcd(g, x)
        if g >= t:
            count += 1
    return count

def gen_small(rng):
    cases = [
        ([], 1, 1),
        ([5], 1, 5),
        ([5], 2, 1),
        ([7], 1, 8),
        ([12, 18, 24, 30], 2, 6),
        ([6, 10, 15, 20], 2, 5),
        ([4, 8, 12, 16], 2, 4),
        ([9, 15, 25], 2, 5),
        ([2, 4, 6, 8, 10], 3, 2),
        ([6, 9, 12, 15], 2, 3),
        ([1, 2, 3, 4], 2, 1),
        ([10, 20, 30, 40], 4, 10),
        ([100, 200, 300], 2, 50),
        ([7, 14, 21, 28], 2, 7),
        ([5, 10, 15, 20, 25], 3, 5),
        ([3, 6, 9, 12, 15, 18], 3, 3),
        ([2, 3, 5, 7, 11], 2, 2),
        ([8, 12, 18, 24], 2, 6),
        ([1, 1, 1, 1], 2, 1),
        ([6, 10, 15, 20], 1, 1),
        ([6, 10, 15, 20], 4, 1),
        ([30, 45, 60], 2, 15),
    ]
    while len(cases) < 25:
        n = rng.randint(0, 7)
        arr = [rng.randint(1, 30) for _ in range(n)]
        k = rng.randint(1, n + 2)
        t = rng.randint(1, 20)
        cases.append((arr, k, t))
    return cases

def gen_large(rng):
    cases = []
    for t in (2, 3, 5):
        n = 200000
        arr = [rng.randint(1, 10 ** 9) for _ in range(n)]
        cases.append((arr, 1000, t))
    return cases
