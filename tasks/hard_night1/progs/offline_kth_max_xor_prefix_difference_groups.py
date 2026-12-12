SPEC = '''
offline_kth_max_xor_prefix_difference_groups(a, queries)

You are given a list `a` of `n` nonnegative integers and a list `queries` of triples `(l, r, k)`.

For each query, consider every nonempty contiguous subarray `a[i:j+1]` with `l <= i <= j <= r`. Compute the XOR of that subarray. Among all such subarray XORs, find the `k`th largest value, using 1-based indexing and counting ties with multiplicity.

Return a list of integers, one per query, in the same order as `queries`. If `k` is not a positive integer or is larger than the number of subarrays in the queried range, return `-1` for that query.

Rules:
- `0 <= n <= 2000`.
- `0 <= m <= 2000`, where `m = len(queries)`.
- Every `a[i]` is an integer with `0 <= a[i] < 2^20`.
- Every query satisfies `0 <= l <= r < n`.
- `k` is an integer; it may be out of range.
- The largest inputs must be handled in about a second.
- Do not enumerate all subarrays or all pairs.

Worked example:
`a = [1, 2, 3]`
`queries = [(0, 2, 1), (0, 2, 3), (1, 2, 2)]`

Subarray XORs in `a[0:3]` are `[1, 2, 3, 3, 1, 0]`, sorted descending as `[3, 3, 2, 1, 1, 0]`.
Subarray XORs in `a[1:3]` are `[2, 3, 1]`, sorted descending as `[3, 2, 1]`.

Return `[3, 2, 2]`.
'''

ENTRY = "offline_kth_max_xor_prefix_difference_groups"

def brute(a, queries):
    answers = []
    n = len(a)
    for query in queries:
        l, r, k = query
        values = []
        if 0 <= l <= r < n:
            for i in range(l, r + 1):
                current = 0
                for j in range(i, r + 1):
                    current ^= a[j]
                    values.append(current)
        if not isinstance(k, int) or k < 1 or k > len(values):
            answers.append(-1)
            continue
        values.sort(reverse=True)
        answers.append(values[k - 1])
    return answers

def gen_small(rng):
    cases = [
        ([], []),
        ([0], [(0, 0, 1)]),
        ([5], [(0, 0, 1)]),
        ([7], [(0, 0, 2)]),
        ([1, 2, 3], [(0, 2, 1), (0, 2, 3), (1, 2, 2)]),
        ([1, 2, 3], [(0, 2, 6)]),
        ([3, 3, 3], [(0, 2, 1), (0, 2, 2), (0, 2, 3), (0, 2, 6)]),
        ([0, 0, 0], [(0, 2, 1), (0, 2, 6)]),
        ([15, 0, 15], [(0, 2, 1), (0, 2, 2), (0, 2, 3), (0, 2, 4), (0, 2, 5), (0, 2, 6), (0, 2, 7), (0, 2, 8), (0, 2, 9)]),
        ([1, 2, 4, 8], [(0, 3, k) for k in range(1, 16)]),
        ([9, 9, 9, 9], [(0, 3, k) for k in range(1, 26)]),
    ]
    for _ in range(20):
        n = rng.randint(0, 4)
        a = [rng.randint(0, 15) for _ in range(n)]
        queries = []
        for _ in range(rng.randint(0, 3)):
            if n == 0:
                continue
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            length = r - l + 1
            max_k = length * (length + 1) // 2
            k = rng.randint(1, max_k + 1)
            queries.append((l, r, k))
        cases.append((a, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 2000
        a = [rng.randint(0, (1 << 20) - 1) for _ in range(n)]
        queries = []
        for _ in range(2000):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            length = r - l + 1
            max_k = length * (length + 1) // 2
            k = rng.randint(1, max_k)
            queries.append((l, r, k))
        cases.append((a, queries))
    return cases
