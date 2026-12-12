SPEC = '''
range_distinct_count_offline: Given an array and many [left,right] queries, return the number of distinct values in each query range using offline processing.

Function signature:
    range_distinct_count_offline(a, queries)

Parameters:
    a: list of integers, length n.
    queries: list of [left, right] pairs, length q. Every query is valid: 0 <= left <= right < n.

Return value:
    A list of q integers. Element i is the number of distinct values in a[left:right+1] for query i.

Rules:
    - All queries are known before answering.
    - Return exactly one integer per query, in the same order as queries.
    - Values are integers in [0, 10**9].
    - Input limits: n <= 200000, q <= 200000.
    - The solution must handle the largest inputs in about one second.

Worked example:
    a = [1, 2, 1, 3]
    queries = [[0, 3], [0, 1], [1, 2], [2, 3]]
    return [3, 2, 2, 2]
'''

ENTRY = "range_distinct_count_offline"

def brute(a, queries):
    result = []
    for query in queries:
        left, right = query
        result.append(len(set(a[left:right + 1])))
    return result

def gen_small(rng):
    cases = [
        ([], []),
        ([5], [[0, 0]]),
        ([7, 7], [[0, 1], [0, 0], [1, 1]]),
        ([7, 8], [[0, 1]]),
        ([1, 2, 1, 3, 2], [[0, 4], [0, 2], [1, 3], [2, 4], [0, 0]]),
        ([0, 0, 0, 0], [[0, 3]]),
        ([10 ** 9, 0, 10 ** 9, 0], [[0, 3], [0, 1], [2, 3]]),
        ([3, 1, 4, 1, 5, 9, 2, 6], [[0, 7], [0, 3], [3, 7], [2, 5]]),
        ([9], [[0, 0], [0, 0]]),
        ([2, 2, 1, 1], [[0, 3], [0, 1], [2, 3], [1, 2]]),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 7)
        a = [rng.randint(0, 4) for _ in range(n)]
        m = rng.randint(0, 6)
        queries = []
        for _ in range(m):
            if n == 0:
                break
            left = rng.randint(0, n - 1)
            right = rng.randint(left, n - 1)
            queries.append([left, right])
        cases.append((a, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        q = 200000
        a = [rng.randint(0, 50000) for _ in range(n)]
        queries = []
        for _ in range(q):
            left = rng.randint(0, n - 1)
            right = rng.randint(left, n - 1)
            queries.append([left, right])
        cases.append((a, queries))
    return cases
