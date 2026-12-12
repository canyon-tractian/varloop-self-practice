SPEC = '''
offline_range_freq_queries(arr, queries)

Given an integer array `arr` of length `n` and a list of queries `queries`, where each query is `[left, right, value]`, return a list of integers with one answer per query, in the same order.

For a query `[left, right, value]`, count indices `i` such that:
- `left <= i <= right`, using 0-based inclusive bounds;
- `arr[i] == value`;
- `i` is an isolated occurrence of `value` in `arr`, meaning `(i == 0 or arr[i - 1] != value) and (i == n - 1 or arr[i + 1] != value)`.

Return the list of counts.

Input limits:
- `0 <= n <= 200000`
- `0 <= len(queries) <= 200000`
- every query satisfies `0 <= left <= right < n`
- array values are integers in the range `-10^9 .. 10^9`
- the largest inputs must be processed in about one second

Worked example:
`arr = [5, 6, 5, 5, 6]`
`queries = [[0, 4, 5], [1, 3, 5], [0, 4, 6]]`
Return `[1, 0, 2]`.
'''

ENTRY = "offline_range_freq_queries"

def brute(arr, queries):
    n = len(arr)
    answers = []
    for query in queries:
        left, right, value = query
        count = 0
        for i in range(left, right + 1):
            if arr[i] != value:
                continue
            left_ok = (i == 0 or arr[i - 1] != value)
            right_ok = (i == n - 1 or arr[i + 1] != value)
            if left_ok and right_ok:
                count += 1
        answers.append(count)
    return answers

def gen_small(rng):
    return [
        ([], []),
        ([5], [[0, 0, 5]]),
        ([5], [[0, 0, 6]]),
        ([5, 5], [[0, 1, 5]]),
        ([5, 5], [[0, 0, 5], [1, 1, 5]]),
        ([5, 6, 5], [[0, 2, 5]]),
        ([5, 5, 6, 5], [[0, 3, 5]]),
        ([1, 2, 1, 2, 1], [[0, 4, 1]]),
        ([1, 1, 2, 2, 1, 1], [[0, 5, 1]]),
        ([7, 7, 7, 7], [[0, 3, 7]]),
        ([7, 7, 7, 7], [[0, 0, 7], [3, 3, 7]]),
        ([3, 4, 3, 4, 3], [[0, 4, 3]]),
        ([3, 4, 3, 4, 3], [[1, 3, 3]]),
        ([2, 2, 2, 1, 2, 2], [[0, 5, 2]]),
        ([2, 1, 2, 1, 2], [[0, 4, 2]]),
        ([9, 8, 9, 8, 9, 8, 9], [[0, 6, 9]]),
        ([1, 2, 3, 4, 5], [[0, 4, 3]]),
        ([1, 2, 3, 4, 5], [[0, 4, 9]]),
        ([1, 2, 3, 4, 5], [[0, 0, 1]]),
        ([1, 2, 3, 4, 5], [[4, 4, 5]]),
        ([5, 5, 6, 6, 5], [[0, 4, 5]]),
        ([5, 6, 5, 6, 5], [[0, 4, 5]]),
        ([4, 4, 4, 4, 4], [[0, 4, 4]]),
        ([4, 4, 4, 4, 4], [[2, 2, 4]]),
        ([1, 2, 1, 2, 1, 2, 1], [[0, 6, 1]]),
        ([1, 2, 1, 2, 1, 2, 1], [[1, 5, 2]]),
        ([10, 20, 30, 40, 50], [[0, 4, 30]]),
        ([10, 20, 30, 40, 50], [[0, 4, 10]]),
        ([10, 20, 30, 40, 50], [[0, 4, 50]]),
        ([1, 1, 2, 2, 3, 3], [[0, 5, 2]]),
        ([1, 1, 2, 2, 3, 3], [[0, 5, 3]]),
        ([1, 1, 2, 2, 3, 3], [[0, 5, 1]]),
    ]

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        arr = [rng.randint(1, 20) for _ in range(n)]
        queries = []
        for _ in range(200000):
            left = rng.randrange(n)
            right = rng.randrange(left, n)
            value = rng.randint(1, 20)
            queries.append([left, right, value])
        cases.append((arr, queries))
    return cases
