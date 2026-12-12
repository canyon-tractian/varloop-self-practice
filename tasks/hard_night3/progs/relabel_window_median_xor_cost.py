import itertools

SPEC = '''
relabel_window_median_xor_cost(a, k)

You are given a list a of n nonnegative integers and an odd window size k.
A window is a contiguous slice of length k. For a window, let median be the
middle element after sorting (k is odd), and let xor be the bitwise XOR of all
window values. A window is valid if either:
  - XOR-compatible: median == xor, or
  - stable rank: all window values are equal.
Relabeling an element means setting it to 0. Choose the minimum number of
elements to relabel so that every length-k window of the modified list is
valid. Return that minimum count. If n < k, return 0. If k == 1, return 0.

Input limits: 0 <= n <= 3000, k is odd and 1 <= k <= 15, and every value in a
is in [0, 255]. The solution must handle n = 3000, k = 5 in about a second.

Worked example:
  a = [1, 2, 3], k = 3
  The only window is [1, 2, 3]. It is invalid. One or two relabels cannot
  make it valid; setting all three elements to 0 gives [0, 0, 0], whose
  median and XOR are both 0. Return 3.
'''

ENTRY = "relabel_window_median_xor_cost"


def brute(a, k):
    n = len(a)
    if k <= 0 or k % 2 == 0:
        raise ValueError("k must be odd and positive")
    if n < k:
        return 0

    def valid_window(w):
        s = sorted(w)
        median = s[k // 2]
        x = 0
        for v in w:
            x ^= v
        stable = all(v == w[0] for v in w)
        return (median == x) or stable

    for size in range(0, n + 1):
        for relabel in itertools.combinations(range(n), size):
            b = list(a)
            for i in relabel:
                b[i] = 0
            ok = True
            for start in range(0, n - k + 1):
                if not valid_window(b[start:start + k]):
                    ok = False
                    break
            if ok:
                return size
    return n


def gen_small(rng):
    cases = [
        ([], 1),
        ([], 3),
        ([], 5),
        ([5], 1),
        ([7], 3),
        ([1, 2, 3], 3),
        ([4, 4, 4], 3),
        ([0, 0, 0], 3),
        ([255, 255, 255], 3),
        ([1, 2, 3, 4, 5], 5),
        ([9, 9, 9, 9, 9], 5),
        ([0, 1, 0, 1, 0], 5),
        ([1, 2, 3, 4, 5, 6, 7], 7),
        ([3, 1, 4, 1, 5, 9, 2, 6], 3),
        ([8, 8, 8, 1, 2, 3], 3),
        ([2, 4, 6, 8, 10], 5),
        ([1, 1, 2, 2, 3, 3], 3),
        ([255, 0, 255, 0, 255], 5),
        ([7, 7, 7, 7, 7, 7, 7, 7, 7], 9),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9], 9),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 9)
        k = rng.choice([1, 3, 5, 7, 9])
        a = [rng.randint(0, 15) for _ in range(n)]
        cases.append((a, k))
    return cases[:30]


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 3000
        k = 5
        a = [rng.randint(0, 255) for _ in range(n)]
        cases.append((a, k))
    return cases
