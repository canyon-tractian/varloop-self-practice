SPEC = '''
order_statistics_sliding_window_kth(stream, k, window_size)

You are given a stream of integers and a fixed window size. Consider every contiguous window of length window_size that starts at index i from 0 through len(stream) - window_size, inclusive. For each window, find the kth-smallest value in that window, where k is 1-based: k=1 means the minimum, k=window_size means the maximum. Ties are counted with multiplicity.

Return a list of integers containing the kth-smallest value for each window, in left-to-right order. If window_size > len(stream), return []. If stream is empty, return [].

Rules:
- stream is a list of integers.
- window_size is a positive integer.
- k is an integer with 1 <= k <= window_size.
- Values are between -1000000 and 1000000 inclusive.
- len(stream) is at most 100000 and window_size is at most 5000.
- The solution must handle the largest allowed inputs in about one second.

Worked example:
order_statistics_sliding_window_kth([3, 1, 2, 4], 2, 2)
Windows: [3, 1], [1, 2], [2, 4].
The 2nd-smallest value in each window is 3, 2, 4.
Return [3, 2, 4].
'''

ENTRY = "order_statistics_sliding_window_kth"

def brute(stream, k, window_size):
    n = len(stream)
    if n < window_size:
        return []
    result = []
    for i in range(0, n - window_size + 1):
        window = stream[i:i + window_size]
        result.append(sorted(window)[k - 1])
    return result

def gen_small(rng):
    cases = [
        ([], 1, 1),
        ([7], 1, 1),
        ([7], 1, 2),
        ([5], 1, 1),
        ([2, 2, 2], 2, 3),
        ([9, 1, 5], 1, 3),
        ([9, 1, 5], 3, 3),
        ([-5, -1, -9], 2, 3),
        ([4], 1, 1),
        ([1, 2], 1, 2),
        ([1, 2], 2, 2),
        ([3, 3, 1], 2, 3),
        ([10, -10, 0], 2, 3),
        ([1, 2, 3, 4, 5], 3, 5),
        ([1, 2, 3, 4, 5], 1, 5),
        ([1, 2, 3, 4, 5], 5, 5),
        ([8, 8, 8, 8], 4, 4),
        ([6, 6, 1, 6], 2, 4),
        ([0], 1, 1),
        ([-100, 100, -50], 2, 3),
        ([2, 1, 2, 1], 1, 2),
        ([2, 1, 2, 1], 2, 2),
        ([5, 4, 3, 2, 1], 3, 5),
        ([5, 4, 3, 2, 1], 1, 5),
        ([5, 4, 3, 2, 1], 5, 5),
    ]
    while len(cases) < 30:
        n = rng.randint(1, 7)
        w = rng.randint(1, n)
        k = rng.randint(1, w)
        stream = [rng.randint(-20, 20) for _ in range(n)]
        cases.append((stream, k, w))
    return cases

def gen_large(rng):
    n = 100000
    w = 5000
    cases = []
    for k in (1, 2500, 5000):
        stream = [rng.randint(-1000000, 1000000) for _ in range(n)]
        cases.append((stream, k, w))
    return cases
