import random

SPEC = '''
small_to_large_xor_mode_query(a, queries)

You are given an integer array `a` of length `n` and a list of queries.
Each query is a triple `(l, r, k)` with `0 <= l <= r < n` and `0 <= k <= 20`.

For a query `(l, r, k)`, consider every subarray `a[i:j+1]` such that `l <= i <= j <= r`.
Compute the bitwise xor `x` of the elements of that subarray.
Let `popcount(x)` be the number of set bits in the binary representation of `x`.
Keep only subarrays whose `popcount(x) <= k`.
Build a frequency map from xor value `x` to the number of kept subarrays with that xor.
Return the xor value with maximal frequency.
If several xor values have the same maximal frequency, return the smaller xor value.
If no subarray satisfies the `k` constraint, return `-1`.

Return a list of answers, one per query, in the same order as `queries`.

Input size limits:
- `0 <= n <= 400`
- `0 <= len(queries) <= 400`
- `0 <= k <= 20`
- `0 <= a[i] < 2**20`
- The solution must handle the largest allowed sizes in about one second.

Worked example:
`a = [3, 1, 2]`
`queries = [(0, 2, 1), (0, 1, 0)]`
For `(0, 2, 1)`, the kept subarray xors are: `1` once, `2` twice, and `0` once, so the answer is `2`.
For `(0, 1, 0)`, no subarray xor has popcount at most `0`, so the answer is `-1`.
Return `[2, -1]`.
'''

ENTRY = "small_to_large_xor_mode_query"


def brute(a, queries):
    n = len(a)
    answers = []
    for query in queries:
        l, r, k = query
        freq = {}
        for i in range(l, r + 1):
            x = 0
            for j in range(i, r + 1):
                x ^= a[j]
                if bin(x).count("1") <= k:
                    freq[x] = freq.get(x, 0) + 1
        if not freq:
            answers.append(-1)
            continue
        best = max(freq.values())
        answers.append(min(x for x, count in freq.items() if count == best))
    return answers


def gen_small(rng):
    cases = [
        ([], []),
        ([0], [(0, 0, 0)]),
        ([0], [(0, 0, 0), (0, 0, 5)]),
        ([5], [(0, 0, 2)]),
        ([5], [(0, 0, 1)]),
        ([1, 1], [(0, 1, 0)]),
        ([1, 1], [(0, 1, 1)]),
        ([2, 3], [(0, 1, 1)]),
        ([3, 1], [(0, 1, 1)]),
        ([4, 4, 4], [(0, 2, 1)]),
        ([7, 7], [(0, 1, 3)]),
        ([8, 8, 8, 8], [(0, 3, 1)]),
        ([1, 2, 4], [(0, 2, 1)]),
        ([1, 2, 4], [(0, 2, 2)]),
        ([5, 5, 5], [(0, 2, 2)]),
        ([6, 3], [(0, 1, 2)]),
        ([9, 9], [(0, 1, 2)]),
        ([10, 5], [(0, 1, 2)]),
        ([12, 3], [(0, 1, 2)]),
        ([15, 1], [(0, 1, 4)]),
        ([2, 2, 1], [(0, 2, 1)]),
        ([3, 3, 2], [(0, 2, 2)]),
        ([7, 8], [(0, 1, 3)]),
        ([9, 7], [(0, 1, 3)]),
        ([11, 13], [(0, 1, 4)]),
        ([0, 0, 0], [(0, 2, 0)]),
        ([1, 0, 1], [(0, 2, 1)]),
        ([2, 1, 3], [(0, 2, 2), (0, 1, 1)]),
    ]
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 400
        a = [rng.randint(0, 2**20 - 1) for _ in range(n)]
        queries = []
        for _ in range(400):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            k = rng.randint(0, 20)
            queries.append((l, r, k))
        cases.append((a, queries))
    return cases
