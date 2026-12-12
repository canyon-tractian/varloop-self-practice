import itertools

SPEC = r'''
largest_common_subsequence_by_min_xor_window_cost(a, b, window)

You are given two arrays a and b of integers and an integer window.
- a and b have length at most 120.
- Every element of a and b is an integer from 0 to 15 inclusive.
- window is an integer from 0 to 15 inclusive.

A common subsequence is a list s of integers that is a subsequence of both a and b: there are indices i_1 < ... < i_k in a and j_1 < ... < j_k in b such that a[i_t] = s[t] = b[j_t] for every t.

For a common subsequence s of length k:
- if k <= 1, its xor window distance is 0;
- otherwise, for t = 1, ..., k - 1 define d_t = (s[t] XOR s[t + 1]) + window, and its xor window distance is min_t d_t.

The function returns a tuple (length, distance):
1. length is the maximum k over all common subsequences s.
2. distance is the maximum xor window distance over all common subsequences s whose length equals length.

If no nonempty common subsequence exists, return (0, 0).

Example: largest_common_subsequence_by_min_xor_window_cost([1, 2, 3], [2, 3, 1], 5) returns (2, 6), because the only maximum-length common subsequence is [2, 3], and (2 XOR 3) + 5 = 6.
'''

ENTRY = "largest_common_subsequence_by_min_xor_window_cost"

def brute(a, b, window):
    best_len = 0
    best_dist = 0
    n = len(a)
    for k in range(0, n + 1):
        for idxs in itertools.combinations(range(n), k):
            s = [a[i] for i in idxs]
            it = iter(b)
            ok = all(any(x == v for x in it) for v in s)
            if not ok:
                continue
            if k <= 1:
                d = 0
            else:
                d = min((s[t] ^ s[t + 1]) + window for t in range(k - 1))
            if k > best_len or (k == best_len and d > best_dist):
                best_len = k
                best_dist = d
    return (best_len, best_dist)

def gen_small(rng):
    tuples = [
        ([], [], 0),
        ([], [1], 3),
        ([1], [], 3),
        ([5], [5], 0),
        ([5], [6], 0),
        ([0], [0], 15),
        ([15], [15], 15),
        ([0, 15], [15, 0], 15),
        ([1, 2], [2, 1], 0),
        ([1, 2], [1, 2], 0),
        ([1, 2, 3], [2, 3, 1], 5),
        ([1, 2, 3], [1, 2, 3], 7),
        ([1, 2, 3], [3, 2, 1], 4),
        ([0, 0, 0], [0, 0], 2),
        ([7, 7], [7, 7], 3),
        ([1, 2, 3, 4], [4, 3, 2, 1], 0),
        ([2, 3], [3, 2], 0),
        ([5, 5, 5], [5, 5], 9),
        ([3, 1, 2], [2, 1, 3], 6),
        ([1, 3], [3, 1], 8),
    ]
    for _ in range(20):
        n = rng.randint(0, 4)
        m = rng.randint(0, 4)
        a = [rng.randint(0, 3) for _ in range(n)]
        b = [rng.randint(0, 3) for _ in range(m)]
        w = rng.randint(0, 3)
        tuples.append((a, b, w))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        a = [rng.randint(0, 15) for _ in range(120)]
        b = [rng.randint(0, 15) for _ in range(120)]
        w = rng.randint(0, 15)
        tuples.append((a, b, w))
    return tuples
