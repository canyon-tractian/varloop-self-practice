import random

SPEC = '''
maximum_common_xor_subsequence(a, b)

Given two arrays a and b of nonnegative integers, find a matching between elements of a and elements of b. A matching is a sequence of pairs (i, j) such that the indices i in a are strictly increasing and the indices j in b are strictly increasing. The xor distance of a pair (i, j) is a[i] XOR b[j].

Choose a matching of maximum possible length. Among all matchings of that length, choose one whose minimum xor distance is as large as possible.

Return a tuple (length, min_xor):
- length is the maximum number of matched pairs.
- min_xor is the maximum possible minimum xor distance over the matched pairs.
- If either array is empty, return (0, None).

Input size limits:
- 0 <= len(a), len(b) <= 40
- 0 <= a[i], b[j] < 2**20
- The solution must handle the largest inputs in about a second.

Worked example:
a = [1, 2]
b = [3, 1]
The best matching matches (a[0], b[0]) and (a[1], b[1]). The xor distances are 1 XOR 3 = 2 and 2 XOR 1 = 3, so the minimum distance is 2.
Return (2, 2).
'''

ENTRY = "maximum_common_xor_subsequence"

def brute(a, b):
    n = len(a)
    m = len(b)
    pairs = []
    best_k = 0
    best_min = None

    def rec(i, j):
        nonlocal best_k, best_min
        if pairs:
            k = len(pairs)
            min_xor = min(x ^ y for x, y in pairs)
            if k > best_k or (k == best_k and (best_min is None or min_xor > best_min)):
                best_k = k
                best_min = min_xor
        for ii in range(i, n):
            for jj in range(j, m):
                pairs.append((a[ii], b[jj]))
                rec(ii + 1, jj + 1)
                pairs.pop()

    rec(0, 0)
    if best_k == 0:
        return (0, None)
    return (best_k, best_min)

def gen_small(rng):
    tuples = [
        ([], []),
        ([], [1, 2, 3]),
        ([1, 2, 3], []),
        ([0], [0]),
        ([0], [1]),
        ([5], [5]),
        ([5], [7]),
        ([1, 2], [3, 1]),
        ([1, 2], [1, 2]),
        ([3, 1, 2], [2, 3, 1]),
        ([0, 0, 0], [0, 0, 0]),
        ([2 ** 20 - 1], [2 ** 20]),
        ([2 ** 20], [2 ** 20 - 1]),
        ([7, 8, 9], [9, 8, 7]),
        ([1, 2, 3, 4], [4, 3, 2, 1]),
        ([10, 20, 30], [30, 20, 10]),
        ([5, 5, 5], [5, 5, 5]),
        ([1, 1, 2], [2, 1, 1]),
        ([2, 1, 2], [1, 2, 1]),
        ([0, 1, 0, 1], [1, 0, 1, 0]),
        ([6, 3, 5], [5, 6, 3]),
        ([4, 1, 7], [7, 4, 1]),
        ([2, 2, 1], [1, 2, 2]),
        ([9, 8, 7, 6], [6, 7, 8, 9]),
        ([15, 14, 13, 12], [12, 13, 14, 15]),
    ]
    while len(tuples) < 30:
        n = rng.randint(0, 4)
        m = rng.randint(0, 4)
        a = [rng.randint(0, 7) for _ in range(n)]
        b = [rng.randint(0, 7) for _ in range(m)]
        tuples.append((a, b))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 40
        m = 40
        a = [rng.randint(0, 2 ** 20 - 1) for _ in range(n)]
        b = [rng.randint(0, 2 ** 20 - 1) for _ in range(m)]
        tuples.append((a, b))
    return tuples
