SPEC = '''
nested_interval_xor_kth_cover(intervals, queries, k)

You are given a laminar (nested) family of intervals and a list of integer point queries.

Input:
- intervals: a list of [left, right, weight], where left <= right, weight is a nonnegative integer, and the family is laminar: for any two intervals, either they are disjoint or one contains the other.
- queries: a list of integers.
- k: a positive integer, 1-indexed.

For each query x, consider every interval [l, r, w] with l <= x <= r. Compute the bitwise XOR of the weights of those covering intervals. If no interval covers x, the XOR is 0.

Return the kth smallest XOR value among the query results. If queries is empty or k is not in [1, len(queries)], return None.

Limits:
- 0 <= len(intervals) <= 200000
- 0 <= len(queries) <= 200000
- 0 <= weight < 2^64
- queries are integers in about [-10^9, 10^9]
- The solution must handle the largest sizes in about a second.

Worked example:
intervals = [[0, 10, 5], [2, 8, 3]]
queries = [5, 1, 9]
k = 2
Covering XORs: at 5: 5 ^ 3 = 6; at 1: 5; at 9: 5.
Sorted values: [5, 5, 6]. The 2nd smallest is 5.
'''

ENTRY = "nested_interval_xor_kth_cover"

def brute(intervals, queries, k):
    if not queries or k < 1 or k > len(queries):
        return None
    values = []
    for x in queries:
        acc = 0
        for interval in intervals:
            l, r, w = interval
            if l <= x <= r:
                acc ^= w
        values.append(acc)
    values.sort()
    return values[k - 1]

def gen_small(rng):
    tuples = [
        ([], [], 1),
        ([], [5], 1),
        ([[0, 10, 5]], [5], 1),
        ([[0, 10, 5]], [11], 1),
        ([[0, 10, 5], [2, 8, 3]], [5], 1),
        ([[0, 10, 5], [2, 8, 3]], [1], 1),
        ([[0, 10, 5], [2, 8, 3]], [9], 1),
        ([[0, 10, 5], [2, 8, 3]], [5, 5], 2),
        ([[0, 10, 5], [2, 8, 3]], [5, 1, 9], 2),
        ([[0, 10, 0]], [5], 1),
        ([[0, 10, 15]], [5], 1),
        ([[0, 10, 7], [1, 9, 7]], [5], 1),
        ([[0, 10, 7], [1, 9, 7]], [0], 1),
        ([[0, 10, 7], [1, 9, 7]], [10], 1),
        ([[0, 10, 7], [1, 9, 7]], [5], 2),
        ([[0, 10, 7], [1, 9, 7]], [5], 0),
        ([[0, 10, 7], [1, 9, 7]], [5], 1),
        ([[0, 10, 1], [2, 8, 2], [4, 6, 4]], [5], 1),
        ([[0, 10, 1], [2, 8, 2], [4, 6, 4]], [3], 1),
        ([[0, 10, 1], [2, 8, 2], [4, 6, 4]], [5], 1),
        ([[0, 10, 1], [2, 8, 2], [4, 6, 4]], [5, 3, 0], 2),
        ([[0, 10, 255]], [5], 1),
        ([[0, 10, 2**64 - 1]], [5], 1),
        ([[0, 10, 2**64 - 1], [1, 9, 2**64 - 1]], [5], 1),
        ([[0, 10, 1], [2, 8, 2], [4, 6, 4]], [5, 5, 5], 3),
    ]
    for _ in range(20):
        n = rng.randint(0, 5)
        intervals = []
        for i in range(n):
            intervals.append([i, 2 * n - i, rng.randint(0, 15)])
        q = rng.randint(0, 5)
        queries = [rng.randint(-1, 2 * n + 1) for _ in range(q)]
        k = rng.randint(0, q + 1)
        tuples.append((intervals, queries, k))
    return tuples

def gen_large(rng):
    out = []
    for _ in range(3):
        n = 200000
        intervals = []
        for i in range(n):
            intervals.append([i, 2 * n - i, rng.getrandbits(64)])
        q = 200000
        queries = [rng.randint(-1, 2 * n + 1) for _ in range(q)]
        k = rng.randint(1, q)
        out.append((intervals, queries, k))
    return out
