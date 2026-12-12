import random

SPEC = '''
range_pair_xor_frequency_count: Given array a and many queries, count unordered pairs (i, j) inside each query window such that a[i] xor a[j] equals the query value x.

Function signature:
    range_pair_xor_frequency_count(a, queries)

Input:
    a: list of n nonnegative integers.
    queries: list of q lists [l, r, x], where 0 <= l <= r < n and x is a nonnegative integer.

Rules:
    - Indices are 0-based and inclusive.
    - For each query, consider unordered pairs i < j with l <= i < j <= r.
    - Count a pair when (a[i] ^ a[j]) == x.
    - Pairs with i == j are never counted, even when x == 0.
    - Return a list of q integers, one count per query, in the same order as queries.

Limits:
    - 0 <= n <= 2000
    - 0 <= q <= 2000
    - 0 <= a[i] < 2**20
    - 0 <= x < 2**20
    - 0 <= l <= r < n
    - The solution must handle the largest sizes in about a second.

Worked example:
    a = [1, 2, 3, 1]
    queries = [[0, 3, 3], [0, 1, 3], [0, 3, 0]]
    returns [2, 1, 1]
    Explanation:
        [0, 3, 3]: pairs (0, 1) and (1, 3) have xor 3, so count 2.
        [0, 1, 3]: pair (0, 1) has xor 3, so count 1.
        [0, 3, 0]: pair (0, 3) has xor 0, so count 1.
'''

ENTRY = "range_pair_xor_frequency_count"


def brute(a, queries):
    answers = []
    n = len(a)
    for query in queries:
        l, r, x = query
        count = 0
        for i in range(l, r + 1):
            for j in range(i + 1, r + 1):
                if (a[i] ^ a[j]) == x:
                    count += 1
        answers.append(count)
    return answers


def gen_small(rng):
    tuples = [
        ([], []),
        ([5], [[0, 0, 5]]),
        ([5], [[0, 0, 0]]),
        ([3, 3], [[0, 1, 0]]),
        ([3, 3], [[0, 1, 3]]),
        ([0, 0, 0], [[0, 2, 0]]),
        ([1, 2, 3], [[0, 2, 1]]),
        ([1, 2, 3], [[0, 2, 3]]),
        ([7, 7, 7, 7], [[0, 3, 0]]),
        ([5, 5, 6], [[0, 2, 3]]),
        ([0, 1, 2, 3], [[0, 3, 3]]),
        ([4, 4, 4], [[0, 2, 4]]),
        ([9, 9], [[0, 1, 9]]),
        ([1, 1, 2], [[0, 2, 3]]),
        ([2, 3], [[0, 1, 1]]),
        ([2, 3], [[0, 1, 5]]),
        ([8, 8, 8], [[0, 2, 0]]),
        ([15, 0, 15], [[0, 2, 15]]),
        ([10, 5, 15], [[0, 2, 5]]),
        ([6, 3, 5], [[0, 2, 7]]),
        ([6, 3, 5], [[0, 2, 5]]),
        ([6, 3, 5], [[0, 2, 3]]),
        ([6, 3, 5], [[0, 2, 6]]),
        ([6, 3, 5], [[0, 2, 0]]),
        ([1, 2, 4, 8], [[0, 3, 3]]),
        ([1, 2, 4, 8], [[0, 3, 0]]),
        ([0, 15], [[0, 1, 15]]),
        ([15, 0], [[0, 1, 15]]),
        ([0, 0], [[0, 1, 0]]),
        ([15, 15], [[0, 1, 0]]),
    ]
    while len(tuples) < 25:
        n = rng.randint(0, 5)
        a = [rng.randint(0, 15) for _ in range(n)]
        q = rng.randint(0, 4)
        queries = []
        for _ in range(q):
            if n == 0:
                break
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            x = rng.randint(0, 15)
            queries.append([l, r, x])
        tuples.append((a, queries))
    return tuples


def gen_large(rng):
    limit = (1 << 20) - 1
    result = []
    for _ in range(3):
        n = 2000
        q = 2000
        a = [rng.randint(0, limit) for _ in range(n)]
        queries = []
        for _ in range(q):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            x = rng.randint(0, limit)
            queries.append([l, r, x])
        result.append((a, queries))
    return result
