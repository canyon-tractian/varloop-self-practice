SPEC = '''
subarray_xor_lt_threshold_query_count(a, queries)

You are given a list a of n nonnegative integers and a list queries of q triples (l, r, k).
For each query, consider every subarray a[i:j+1] with l <= i <= j <= r. Compute the bitwise XOR of its elements. Count how many of those subarrays have XOR strictly less than k. Return a list of q integers, in the same order as queries.

Rules:
- Indices are 0-based and inclusive.
- For every query, 0 <= l <= r < n.
- a[i] and k are nonnegative integers.
- The XOR is the usual bitwise XOR of the subarray elements.
- Return exactly one integer per query.

Limits:
- 0 <= n <= 200000.
- 0 <= q <= 50000.
- 0 <= a[i] <= 1000000000 and 0 <= k <= 1000000000.
- A correct solution must handle the largest sizes in about a second.

Worked example:
a = [1, 2, 3]
queries = [(0, 2, 3), (0, 1, 2)]
Return [4, 1].
For (0, 2, 3), the qualifying subarrays are [1], [2], [2, 3], and [1, 2, 3].
For (0, 1, 2), only [1] qualifies.
'''

ENTRY = "subarray_xor_lt_threshold_query_count"

def brute(a, queries):
    n = len(a)
    out = []
    for query in queries:
        l, r, k = query
        count = 0
        for i in range(l, r + 1):
            x = 0
            for j in range(i, r + 1):
                x ^= a[j]
                if x < k:
                    count += 1
        out.append(count)
    return out

def gen_small(rng):
    cases = [
        ([], []),
        ([0], [(0, 0, 0), (0, 0, 1)]),
        ([5], [(0, 0, 5), (0, 0, 6)]),
        ([1, 2, 3], [(0, 2, 3), (0, 1, 2)]),
        ([1, 2, 3], [(0, 2, 0)]),
        ([7, 8, 9, 10], [(0, 3, 8), (1, 2, 5), (0, 0, 100)]),
        ([15, 15, 15], [(0, 2, 16), (0, 2, 15)]),
        ([0, 0, 0], [(0, 2, 1), (0, 2, 0)]),
        ([2, 3, 1], [(0, 2, 2), (0, 2, 3)]),
        ([255, 0, 255], [(0, 2, 256), (0, 2, 255)]),
        ([1], [(0, 0, 1), (0, 0, 2)]),
        ([9, 9, 9, 9], [(0, 3, 10), (0, 3, 9)]),
    ]
    for _ in range(18):
        n = rng.randint(0, 5)
        a = [rng.randint(0, 15) for _ in range(n)]
        q = rng.randint(0, 4)
        queries = []
        for _ in range(q):
            if n == 0:
                break
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            k = rng.randint(0, 20)
            queries.append((l, r, k))
        cases.append((a, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        a = [rng.randint(0, 1000000000) for _ in range(n)]
        q = 50000
        queries = []
        for _ in range(q):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            k = rng.randint(0, 1000000000)
            queries.append((l, r, k))
        cases.append((a, queries))
    return cases
