SPEC = '''
frequency_threshold_count_cdq(arr, queries)

Given an integer array `arr` and a list of queries, answer each query independently.

For a query `(l, r, freq, k)`:
- `l` and `r` are inclusive 0-based indices into `arr`, with `0 <= l <= r < len(arr)`.
- `freq` is an integer value.
- `k` is an integer with `k >= 1`.
- Count the indices `i` in `[l, r]` such that `arr[i] == freq` and the frequency of `freq` in `arr` is at least `k`.

Return a list of integers, one per query, in the same order as `queries`.

Constraints:
- `0 <= len(arr) <= 200000`.
- `0 <= len(queries) <= 200000`.
- Array values are arbitrary integers.
- `1 <= k <= len(arr)`.
- The solution must handle the largest sizes in about one second.

Worked example:
`arr = [1, 2, 1, 2, 3]`
`queries = [(0, 4, 1, 2), (0, 4, 3, 1), (0, 4, 2, 2)]`
Frequencies are `{1: 2, 2: 2, 3: 1}`.
- Query `(0, 4, 1, 2)`: indices `0` and `2` match, so answer `2`.
- Query `(0, 4, 3, 1)`: index `4` matches, so answer `1`.
- Query `(0, 4, 2, 2)`: indices `1` and `3` match, so answer `2`.

Return `[2, 1, 2]`.
'''

ENTRY = "frequency_threshold_count_cdq"

def brute(arr, queries):
    counts = {}
    for x in arr:
        counts[x] = counts.get(x, 0) + 1
    answers = []
    for query in queries:
        l, r, freq, k = query
        total = 0
        for i in range(l, r + 1):
            if arr[i] == freq and counts.get(arr[i], 0) >= k:
                total += 1
        answers.append(total)
    return answers

def gen_small(rng):
    return [
        ([], []),
        ([5], [(0, 0, 5, 1)]),
        ([5], [(0, 0, 5, 2)]),
        ([1, 1, 2], [(0, 2, 1, 2)]),
        ([1, 1, 2], [(0, 2, 2, 2)]),
        ([1, 2, 1, 2], [(0, 3, 1, 2)]),
        ([1, 2, 1, 2], [(0, 3, 1, 3)]),
        ([7, 7, 7, 8], [(0, 3, 7, 3)]),
        ([7, 7, 7, 8], [(0, 3, 8, 4)]),
        ([3, 3, 4, 4, 5], [(0, 4, 3, 2)]),
        ([3, 3, 4, 4, 5], [(0, 4, 4, 2)]),
        ([3, 3, 4, 4, 5], [(0, 4, 5, 2)]),
        ([9, 9, 9, 9, 1, 1], [(0, 5, 9, 4)]),
        ([9, 9, 9, 9, 1, 1], [(0, 5, 1, 2)]),
        ([2, 2, 2, 2, 2, 2], [(0, 5, 2, 6)]),
        ([2, 2, 2, 2, 2, 2], [(0, 5, 2, 7)]),
        ([1, 2, 3, 4, 5], [(0, 4, 3, 1)]),
        ([1, 2, 3, 4, 5], [(0, 4, 6, 1)]),
        ([5, 5, 6, 6, 7, 7, 8], [(0, 6, 8, 1)]),
        ([5, 5, 6, 6, 7, 7, 8], [(0, 6, 5, 2)]),
        ([5, 5, 6, 6, 7, 7, 8], [(0, 6, 7, 2)]),
        ([5, 5, 6, 6, 7, 7, 8], [(0, 6, 8, 2)]),
        ([4, 4, 4, 4, 4, 4, 4, 4], [(0, 7, 4, 8)]),
        ([4, 4, 4, 4, 4, 4, 4, 4], [(0, 7, 4, 9)]),
        ([10, 20, 10, 20, 10, 20], [(0, 5, 10, 3)]),
        ([10, 20, 10, 20, 10, 20], [(0, 5, 20, 3)]),
        ([10, 20, 10, 20, 10, 20], [(0, 5, 10, 4)]),
        ([1, 1, 2, 2, 3, 3, 4, 4], [(0, 7, 2, 2)]),
        ([1, 1, 2, 2, 3, 3, 4, 4], [(0, 7, 4, 3)]),
        ([8, 8, 8, 1, 1, 2], [(0, 5, 8, 3), (0, 5, 1, 2), (0, 5, 2, 1)]),
    ]

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        arr = [rng.randint(1, 5000) for _ in range(n)]
        queries = []
        for _ in range(200000):
            l = rng.randrange(n)
            r = rng.randrange(n)
            if l > r:
                l, r = r, l
            freq = rng.randint(1, 5000)
            k = rng.randint(1, 100)
            queries.append((l, r, freq, k))
        cases.append((arr, queries))
    return cases
