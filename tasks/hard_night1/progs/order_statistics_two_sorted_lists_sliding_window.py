SPEC = '''order_statistics_two_sorted_lists_sliding_window(a, b, k, w)

You are given two fixed-length integer arrays a and b of the same length n. Each array is sorted in nondecreasing order. w is a window size with 1 <= w <= n, and k is an order statistic with 1 <= k <= w.

For every start index s from 0 to n - w inclusive, form the list of w pair products
    vals(s) = [a[s + j] * b[s + j] for j in range(w)].
Let kth_largest(vals(s), k) be the kth element of vals(s) when the values are sorted in descending order (k = 1 is the maximum).

Return a list of length n - w + 1 whose i-th element is kth_largest(vals(i), k), for i = 0, ..., n - w.

Input size limits: 1 <= n <= 50000, 1 <= w <= n, 1 <= k <= w. The largest test cases have n = 50000 and w = 25000; a correct solution must process all three such cases in about one second.

Worked example:
order_statistics_two_sorted_lists_sliding_window([1, 2, 3], [4, 5, 6], 2, 2)
returns [4, 10].
For s = 0, vals = [1*4, 2*5] = [4, 10], and the 2nd largest value is 4. For s = 1, vals = [2*5, 3*6] = [10, 18], and the 2nd largest value is 10.
'''

ENTRY = "order_statistics_two_sorted_lists_sliding_window"

def brute(a, b, k, w):
    n = len(a)
    out = []
    for s in range(0, n - w + 1):
        vals = [a[s + j] * b[s + j] for j in range(w)]
        ordered = sorted(vals, reverse=True)
        out.append(ordered[k - 1])
    return out

def gen_small(rng):
    cases = [
        ([5], [7], 1, 1),
        ([1, 2, 3], [4, 5, 6], 2, 2),
        ([-3, -1, 0, 2], [-2, -1, 1, 4], 2, 4),
        ([1, 1, 1, 1], [2, 2, 2, 2], 3, 4),
        ([0, 0, 0], [0, 0, 0], 1, 3),
        ([-5, -4, -3, -2, -1], [-5, -4, -3, -2, -1], 2, 5),
        ([-10**9, 10**9], [-10**9, 10**9], 1, 2),
        ([-10**9, 10**9], [-10**9, 10**9], 2, 2),
        ([3, 3, 4], [4, 4, 5], 1, 3),
        ([1, 2, 3, 4, 5], [1, 2, 3, 4, 5], 3, 5),
        ([-2, -1, 1], [-1, 0, 2], 2, 3),
        ([7], [-9], 1, 1),
        ([2, 2, 2, 2, 2], [3, 3, 3, 3, 3], 5, 5),
        ([-4, -2, 0, 2, 4], [-4, -2, 0, 2, 4], 4, 5),
        ([1, 1, 2, 2, 3, 3], [1, 1, 2, 2, 3, 3], 4, 6),
        ([5, 5, 5, 5], [1, 1, 1, 1], 2, 4),
        ([1, 2, 3, 4, 5, 6], [1, 2, 3, 4, 5, 6], 6, 6),
        ([1, 2, 3, 4, 5, 6], [1, 2, 3, 4, 5, 6], 1, 6),
        ([-1, 0, 1], [-1, 0, 1], 2, 3),
        ([10, 20, 30], [10, 20, 30], 2, 3),
        ([1, 2], [1, 2], 1, 2),
        ([1, 2], [1, 2], 2, 2),
        ([4, 4, 4, 4, 4, 4], [2, 2, 2, 2, 2, 2], 3, 6),
        ([-7, -3, 0, 8], [-9, -2, 1, 6], 3, 4),
        ([9, 9, 1], [1, 9, 9], 1, 3),
    ]
    while len(cases) < 30:
        n = rng.randint(1, 6)
        w = rng.randint(1, n)
        k = rng.randint(1, w)
        a = sorted(rng.randint(-4, 4) for _ in range(n))
        b = sorted(rng.randint(-4, 4) for _ in range(n))
        cases.append((a, b, k, w))
    return cases

def gen_large(rng):
    cases = []
    for n, w, k in [(50000, 25000, 10000), (50000, 25000, 15000), (50000, 25000, 20000)]:
        a = sorted(rng.randint(-1000000, 1000000) for _ in range(n))
        b = sorted(rng.randint(-1000000, 1000000) for _ in range(n))
        cases.append((a, b, k, w))
    return cases
