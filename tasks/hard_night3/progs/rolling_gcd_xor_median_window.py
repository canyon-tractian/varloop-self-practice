import random

SPEC = '''
rolling_gcd_xor_median_window(a, k, stream)

a is a list of exactly k integers. stream is a list of m integers.
For i = 0, ..., m, window_i is the current k-element window after i sliding
insert/delete steps:
  window_0 = a
  window_i = window_{i-1}[1:] + [stream[i-1]]   for i >= 1

The median of a window is the lower median: sort the k values and return
sorted[(k - 1) // 2]. For even k this is the smaller of the two middle values.

Return the bitwise XOR of median(window_i) for i = 0, 1, ..., m.

Limits: 1 <= k <= 5000, 0 <= m <= 50000, and every value is an integer
between 0 and 10**9 inclusive. The solution must handle the largest cases in
about one second.

Worked example:
  a = [3, 1, 2], k = 3, stream = [4, 5]
  windows: [3, 1, 2], [1, 2, 4], [2, 4, 5]
  medians: 2, 2, 4
  return 2 ^ 2 ^ 4 = 4
'''

ENTRY = "rolling_gcd_xor_median_window"


def brute(a, k, stream):
    windows = [list(a)]
    cur = list(a)
    for x in stream:
        cur = cur[1:] + [x]
        windows.append(list(cur))

    def median(w):
        s = sorted(w)
        return s[(k - 1) // 2]

    ans = 0
    for w in windows:
        ans ^= median(w)
    return ans


def gen_small(rng):
    cases = [
        ([5], 1, []),
        ([7], 1, [1, 2, 3]),
        ([4, 1], 2, []),
        ([4, 1], 2, [9]),
        ([9, 9, 9], 3, [9, 9]),
        ([1, 2, 3, 4], 4, []),
        ([5, 1, 4, 2, 3], 5, []),
        ([10**9, 0], 2, [10**9]),
        ([0, 0, 0, 0], 4, [1, 2, 3]),
        ([8, 3, 8, 3], 4, [8, 3, 8]),
        ([2, 2, 2, 2, 2], 5, [2, 2, 2]),
        ([6, 1], 2, [5, 9, 2]),
        ([1, 2, 3, 4, 5, 6], 6, [7]),
        ([13, 7, 13, 2, 9], 5, [4, 4, 4]),
        ([0], 1, [10**9, 0, 10**9]),
    ]
    while len(cases) < 25:
        k = rng.randint(1, 5)
        a = [rng.randint(0, 20) for _ in range(k)]
        m = rng.randint(0, 5)
        stream = [rng.randint(0, 20) for _ in range(m)]
        cases.append((a, k, stream))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        k = 5000
        m = 50000
        a = [rng.randint(0, 10**9) for _ in range(k)]
        stream = [rng.randint(0, 10**9) for _ in range(m)]
        cases.append((a, k, stream))
    return cases
