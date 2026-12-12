import itertools
import random

SPEC = '''count_prefix_xor_distinct_partitions(arr, k)

Given a list arr of integers and an integer k with 1 <= k <= 3, count the number of ways to split arr into exactly k nonempty consecutive subarrays such that the k subarray xor values are pairwise distinct.

Return the count as an integer. If k > len(arr), return 0. If k < 1, return 0. A single-element array with k = 1 has exactly one partition and returns 1.

Input size limits: 0 <= len(arr) <= 50000, 1 <= k <= 3, and array values are integers. The solution must handle the largest inputs in about one second.

Worked example: arr = [1, 2, 3, 4], k = 2. The valid splits are [1]|[2,3,4], [1,2]|[3,4], and [1,2,3]|[4], so the function returns 3.'''

ENTRY = "count_prefix_xor_distinct_partitions"


def brute(arr, k):
    n = len(arr)
    if k < 1 or k > n:
        return 0
    if k == 1:
        return 1

    prefix = [0] * (n + 1)
    for i, x in enumerate(arr, start=1):
        prefix[i] = prefix[i - 1] ^ x

    count = 0
    for cut in itertools.combinations(range(1, n), k - 1):
        bounds = (0,) + cut + (n,)
        xors = []
        for a, b in zip(bounds, bounds[1:]):
            xors.append(prefix[b] ^ prefix[a])
        if len(set(xors)) == k:
            count += 1
    return count


def gen_small(rng):
    return [
        ([], 1),
        ([], 2),
        ([5], 1),
        ([5], 2),
        ([1, 2], 1),
        ([1, 2], 2),
        ([1, 1], 2),
        ([1, 2, 3], 2),
        ([1, 2, 3], 3),
        ([5, 5, 5], 2),
        ([0, 0, 0], 2),
        ([7, 7, 7, 7], 2),
        ([1, 2, 3, 4], 2),
        ([1, 2, 3, 4], 3),
        ([1, 2, 3, 4], 4),
        ([9, 9, 9, 9, 9], 3),
        ([1, 2, 3, 4, 5], 2),
        ([1, 2, 3, 4, 5], 3),
        ([1, 2, 3, 4, 5], 5),
        ([3, 1, 4, 1, 5, 9], 3),
        ([3, 1, 4, 1, 5, 9], 4),
        ([2, 4, 6, 8], 2),
        ([2, 4, 6, 8], 4),
        ([10, 20, 30, 40], 2),
        ([10, 20, 30, 40], 3),
        ([10 ** 9, 10 ** 9], 2),
        ([2 ** 31 - 1, 2 ** 31 - 1], 2),
        ([0, 0, 0, 0, 0, 0], 3),
        ([123456789, 987654321, 555], 2),
        ([1, 2, 3, 4, 5, 6], 3),
        ([8, 4, 2, 1], 4),
    ]


def gen_large(rng):
    return [
        ([rng.randrange(0, 2 ** 31) for _ in range(50000)], 3)
        for _ in range(3)
    ]
