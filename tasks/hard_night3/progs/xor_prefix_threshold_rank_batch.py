SPEC = '''
xor_prefix_threshold_rank_batch(arr, queries)

Given an integer array `arr` of length `n`, define the prefix XORs
`P[i] = arr[0] ^ arr[1] ^ ... ^ arr[i]` for `i = 0 .. n-1`.

`queries` is a list of `(right, threshold)` pairs. `right` is an inclusive 0-based index into the prefix-XOR array, so it must satisfy `0 <= right < n`. For each query, count how many prefix XORs `P[i]` with `0 <= i <= right` are strictly greater than `threshold`.

Return a list of integers, one per query, in the same order as `queries`.

Input limits:
- `0 <= n <= 200000`
- `0 <= len(queries) <= 200000`
- `0 <= arr[i] < 2^30`
- `0 <= threshold < 2^30`
- `0 <= right < n`
- The solution must handle the largest sizes in about one second.

Worked example:
`arr = [1, 2, 3, 4]`
`P = [1, 3, 0, 4]`
`queries = [(3, 2), (1, 3), (2, 0)]`
Returns `[2, 0, 2]`.
'''

ENTRY = "xor_prefix_threshold_rank_batch"

def brute(arr, queries):
    pref = []
    cur = 0
    for x in arr:
        cur ^= x
        pref.append(cur)
    ans = []
    for q in queries:
        right, threshold = q
        cnt = 0
        for i in range(right + 1):
            if pref[i] > threshold:
                cnt += 1
        ans.append(cnt)
    return ans

def gen_small(rng):
    cases = [
        ([], []),
        ([0], [(0, 0)]),
        ([5], [(0, 4), (0, 5)]),
        ([1, 2, 3, 4], [(3, 2), (1, 3), (2, 0)]),
        ([7, 7, 7], [(2, 7), (2, 6)]),
        ([0, 0, 0], [(2, 0)]),
        ([10**9, 10**9], [(1, 10**9), (1, 10**9 - 1)]),
        ([1, 2, 3, 4, 5], [(0, 0), (1, 1), (2, 2), (3, 3), (4, 4)]),
        ([3, 1, 4, 1, 5, 9], [(5, 9), (5, 8), (0, 2)]),
        ([2**29, 2**29, 1], [(2, 0), (2, 2**29)]),
        ([9, 8, 7, 6, 5, 4, 3, 2, 1, 0], [(9, 5), (4, 5), (0, 9)]),
        ([1, 1, 1, 1], [(3, 0), (3, 1)]),
        ([13, 7, 13, 7], [(3, 13), (3, 6), (1, 7)]),
        ([2, 4, 8, 16], [(3, 15), (3, 16), (2, 7)]),
    ]
    for _ in range(20):
        n = rng.randint(0, 6)
        arr = [rng.randint(0, 15) for _ in range(n)]
        if n == 0:
            queries = []
        else:
            queries = [
                (rng.randint(0, n - 1), rng.randint(0, 15))
                for _ in range(rng.randint(0, 5))
            ]
        cases.append((arr, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        arr = [rng.randint(0, (1 << 30) - 1) for _ in range(n)]
        queries = [
            (rng.randint(0, n - 1), rng.randint(0, (1 << 30) - 1))
            for _ in range(200000)
        ]
        cases.append((arr, queries))
    return cases
