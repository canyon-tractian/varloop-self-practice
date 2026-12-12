SPEC = '''offline_quantile_batch_from_k_sorted_streams(streams, queries)

Given k sorted streams and many query indices, answer offline the global t-th smallest value.

Function signature:
    offline_quantile_batch_from_k_sorted_streams(streams, queries)

Arguments:
    streams: list of k lists of integers. Each inner list is sorted in nondecreasing order.
    queries: list of integers. Every query t is guaranteed to satisfy 1 <= t <= total number of elements across all streams. Queries may repeat.

Return value:
    A list of integers with the same length as queries. The i-th returned value is the t-th smallest element among all elements from all streams, using 1-based indexing. Ties are reported only by value.

Rules:
    - Do not mutate the input streams.
    - Values are arbitrary Python integers.
    - The solution must handle the largest allowed inputs in about a second.

Input size limits:
    - 0 <= k <= 64
    - total number of elements N = sum(len(s) for s in streams) <= 180000
    - 0 <= len(queries) <= 12000
    - each value is an integer in [-2147483648, 2147483647]

Worked example:
    streams = [[1, 4, 9], [2, 4, 8], [3, 5]]
    queries = [1, 3, 5, 7]
    The combined sorted values are [1, 2, 3, 4, 4, 5, 8, 9].
    Therefore the return value is [1, 3, 4, 8].
'''

ENTRY = "offline_quantile_batch_from_k_sorted_streams"

def brute(streams, queries):
    answers = []
    for t in queries:
        values = []
        for stream in streams:
            values.extend(stream)
        values.sort()
        answers.append(values[t - 1])
    return answers

def gen_small(rng):
    cases = [
        ([], []),
        ([[]], []),
        ([[5]], [1]),
        ([[1, 2, 3]], [1, 2, 3]),
        ([[1, 2], [2, 3]], [1, 2, 3, 4]),
        ([[7, 7, 7], [7, 7]], [1, 3, 5]),
        ([[-2147483648, 2147483647]], [1, 2]),
        ([[2, 2, 2], [2]], [1, 4]),
        ([[10], [20], [30]], [1, 2, 3]),
        ([[1, 5], [2, 5], [3, 5]], [1, 6]),
        ([[9], [8], [7]], [1, 3]),
        ([[4, 4, 1]], [1, 3]),
        ([[6], [6], [6], [6]], [1, 2, 3, 4]),
        ([[0, 0, 0, 1], [0, 2]], [1, 3, 6]),
    ]
    for _ in range(22):
        k = rng.randint(0, 4)
        streams = []
        total = 0
        for _ in range(k):
            length = rng.randint(0, 4)
            stream = [rng.randint(-5, 5) for _ in range(length)]
            stream.sort()
            streams.append(stream)
            total += length
        if total == 0:
            queries = []
        else:
            queries = [rng.randint(1, total) for _ in range(rng.randint(0, 5))]
        cases.append((streams, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        k = 36
        length = 5000
        streams = []
        for _ in range(k):
            stream = [rng.randint(-2147483648, 2147483647) for _ in range(length)]
            stream.sort()
            streams.append(stream)
        total = k * length
        queries = [rng.randint(1, total) for _ in range(12000)]
        cases.append((streams, queries))
    return cases
