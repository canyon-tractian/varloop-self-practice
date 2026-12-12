import random

SPEC = '''
query_interval_majority_value_batch(nums, queries)

You are given an integer array nums of length n (0 <= n <= 200000) and a list queries of q intervals (0 <= q <= 200000). Each interval is a list [l, r] with 0 <= l <= r < n, using 0-based inclusive bounds.

For each interval, consider the subarray nums[l:r + 1]. Return the unique value that occurs in more than half of the chosen interval elements, i.e. its count is strictly greater than len(subarray) / 2. If no value satisfies this condition, return -1 for that interval. At most one value can satisfy the condition for a given interval.

Return a list of q integers, one answer per query, in the same order as queries.

Rules:
- nums contains integers with absolute value at most 10^9.
- queries contains valid inclusive 0-based intervals.
- The solution must handle n = 200000 and q = 200000 in about a second.
- Do not modify nums or queries.

Worked example:
nums = [2, 2, 1, 2, 3]
queries = [[0, 2], [0, 4], [1, 3], [2, 4]]
Returns [2, 2, 2, -1].
'''

ENTRY = "query_interval_majority_value_batch"


def brute(nums, queries):
    answers = []
    for query in queries:
        l, r = query
        sub = nums[l:r + 1]
        counts = {}
        for value in sub:
            counts[value] = counts.get(value, 0) + 1
        half = len(sub) / 2
        answer = -1
        for value, count in counts.items():
            if count > half:
                answer = value
                break
        answers.append(answer)
    return answers


def gen_small(rng):
    cases = [
        ([], []),
        ([5], [[0, 0]]),
        ([7, 7], [[0, 1]]),
        ([1, 2], [[0, 1]]),
        ([1, 1, 2], [[0, 2]]),
        ([1, 2, 3], [[0, 2]]),
        ([9, 9, 9, 9], [[0, 3]]),
        ([3, 4, 5, 6], [[0, 3]]),
        ([10, 20, 10, 30, 10], [[0, 4]]),
        ([100, 200, 100, 200], [[0, 3]]),
        ([-5, -5, 7], [[0, 2]]),
        ([5, 5, 5, 5, 6, 6], [[0, 5]]),
        ([1, 2, 2, 3, 3], [[0, 4]]),
        ([8, 8, 8, 9, 9], [[0, 4]]),
        ([1, 1, 2, 2, 3], [[0, 4]]),
        ([42], [[0, 0]]),
        ([1, 2, 1, 2, 1, 2], [[0, 5]]),
        ([1, 1, 2, 2, 2, 3], [[0, 5]]),
        ([1, 1, 2, 2, 2, 2], [[0, 5]]),
        ([5, 5, 5, 5, 5, 6, 6, 6], [[0, 7]]),
        ([4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 1], [[0, 10]]),
        ([2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 3], [[0, 11]]),
        ([1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2], [[0, 12]]),
        ([1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2], [[0, 13]]),
        ([1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 7, 7, 8, 8, 9, 9, 10, 10], [[0, 19]]),
    ]
    for _ in range(12):
        n = rng.randint(0, 6)
        nums = [rng.randint(-3, 3) for _ in range(n)]
        queries = []
        for _ in range(rng.randint(0, 4)):
            if n == 0:
                continue
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            queries.append([l, r])
        cases.append((nums, queries))
    return cases


def gen_large(rng):
    n = 200000
    q = 200000

    nums1 = [1] * 100000 + [2] * 100000
    queries1 = [[0, n - 1], [0, 99999], [100000, n - 1]]
    while len(queries1) < q:
        l = rng.randint(0, n - 1)
        r = rng.randint(l, n - 1)
        queries1.append([l, r])

    nums2 = list(range(n))
    queries2 = [[0, 0], [0, n - 1]]
    while len(queries2) < q:
        l = rng.randint(0, n - 1)
        r = rng.randint(l, n - 1)
        queries2.append([l, r])

    nums3 = [7] * 150000 + [8] * 50000
    queries3 = [[0, n - 1], [0, 149999], [150000, n - 1]]
    while len(queries3) < q:
        l = rng.randint(0, n - 1)
        r = rng.randint(l, n - 1)
        queries3.append([l, r])

    return [(nums1, queries1), (nums2, queries2), (nums3, queries3)]
