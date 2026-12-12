SPEC = '''
kth_xor_nearest_in_prefix_batch(arr, queries)

arr is a list of n nonnegative integers. queries is a list of tuples (l, r, q, k), where 0 <= l <= r < n, q is a nonnegative integer, and k is an integer. For each query, consider the inclusive subarray arr[l:r+1]. For each value x in the subarray compute the XOR distance d(x) = x xor q as an integer. Sort the values by key (d(x), x), ascending. Return the kth value (1-based) in that sorted order. If k is not between 1 and len(subarray), return None for that query. The function returns a list with one result per query, in query order.

Limits: 0 <= n <= 100000; 0 <= len(queries) <= 100000; 0 <= arr[i], q < 2^20; valid queries have 1 <= k <= len(subarray). Values are padded to 20 bits for XOR. The solution must handle the largest sizes in about one second.

Worked example:
arr = [5, 3, 6, 9]
queries = [(0, 3, 7, 1), (0, 3, 7, 4), (0, 3, 7, 5)]
For q = 7:
5 xor 7 = 2
3 xor 7 = 4
6 xor 7 = 1
9 xor 7 = 14
Sorted by (d(x), x): (1, 6), (2, 5), (4, 3), (14, 9).
Thus k = 1 returns 6, k = 4 returns 9, and k = 5 returns None.
Return [6, 9, None].
'''

ENTRY = "kth_xor_nearest_in_prefix_batch"

def brute(arr, queries):
    results = []
    for query in queries:
        l, r, q, k = query
        if not (0 <= l <= r < len(arr)):
            results.append(None)
            continue
        values = arr[l:r + 1]
        if not isinstance(k, int) or isinstance(k, bool) or k < 1 or k > len(values):
            results.append(None)
            continue
        ordered = sorted(values, key=lambda x: (x ^ q, x))
        results.append(ordered[k - 1])
    return results

def gen_small(rng):
    tuples = [
        ([], []),
        ([0], [(0, 0, 0, 1)]),
        ([0], [(0, 0, 0, 2)]),
        ([5], [(0, 0, 7, 1)]),
        ([5, 5, 5], [(0, 2, 0, 2)]),
        ([1, 2, 3, 4], [(0, 3, 0, 2)]),
        ([15, 0, 8, 9], [(0, 3, 15, 1)]),
        ([0, 2 ** 20 - 1], [(0, 1, 2 ** 20 - 1, 1)]),
        ([7, 7, 7, 7], [(0, 3, 7, 4)]),
        ([1, 2, 3, 4, 5], [(0, 4, 3, 3)]),
        ([10, 20, 30, 40], [(1, 2, 25, 1)]),
        ([0, 1, 2, 3, 4, 5, 6, 7], [(0, 7, 7, 8)]),
        ([0, 1, 2, 3, 4, 5, 6, 7], [(0, 7, 7, 9)]),
        ([255, 0, 255], [(0, 2, 255, 2)]),
        ([2, 3, 5, 6], [(0, 3, 1, 2)]),
        ([9, 8, 7, 6, 5], [(0, 4, 9, 3)]),
        ([4, 4, 1, 1], [(0, 3, 4, 2)]),
        ([0, 0, 0, 1], [(0, 3, 1, 4)]),
        ([2 ** 20 - 1, 0], [(0, 1, 2 ** 20 - 1, 2)]),
        ([1, 3, 5, 7, 9], [(0, 4, 5, 2)]),
        ([6, 1, 4, 2, 8], [(0, 4, 7, 5)]),
        ([3, 6, 9, 12], [(0, 3, 5, 2)]),
        ([0, 1, 2, 3], [(0, 3, 3, 1)]),
        ([0, 1, 2, 3], [(0, 3, 3, 4)]),
        ([0, 1, 2, 3], [(0, 3, 3, 5)]),
    ]
    for _ in range(10):
        n = rng.randint(1, 6)
        arr = [rng.randint(0, 15) for _ in range(n)]
        queries = []
        for _ in range(rng.randint(1, 4)):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            q = rng.randint(0, 15)
            k = rng.randint(1, n + 1)
            queries.append((l, r, q, k))
        tuples.append((arr, queries))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 100000
        arr = [rng.randint(0, 2 ** 20 - 1) for _ in range(n)]
        queries = []
        for _ in range(100000):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            q = rng.randint(0, 2 ** 20 - 1)
            k = rng.randint(1, r - l + 1)
            queries.append((l, r, q, k))
        tuples.append((arr, queries))
    return tuples
