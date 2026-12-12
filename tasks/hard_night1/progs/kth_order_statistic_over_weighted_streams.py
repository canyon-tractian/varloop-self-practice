import random

SPEC = '''
kth_order_statistic_over_weighted_streams(streams, k)

You are given k_streams sorted weighted streams. The argument `streams` is a list of lists.
Each inner list is sorted by value ascending and contains pairs [value, weight].
Within one stream, values are distinct. Across streams, equal values may appear.
`weight` is a positive integer. The weighted multiset is formed by taking each pair
[value, weight] and including `value` exactly `weight` times.

Return the kth smallest element of that weighted multiset, using 1-based indexing.
If k is not a positive integer, or k is greater than the total weight, return None.

Limits:
- 0 <= number of streams <= 60
- total number of pairs across all streams <= 20000
- values are integers from -10^9 to 10^9
- weights are integers from 1 to 10^9
- k is an integer from 1 to total_weight + 1
- The solution must handle the largest sizes in about a second.

Worked example:
streams = [[[1, 2], [4, 1]], [[2, 3], [4, 2]]]
k = 4
The weighted multiset is [1, 1, 2, 2, 2, 4, 4, 4, 4].
The 4th smallest element is 2, so return 2.
'''

ENTRY = "kth_order_statistic_over_weighted_streams"


def brute(streams, k):
    if not isinstance(k, int) or k < 1:
        return None
    values = []
    for stream in streams:
        for pair in stream:
            value, weight = pair
            values.extend([value] * weight)
    if k > len(values):
        return None
    values.sort()
    return values[k - 1]


def gen_small(rng):
    cases = [
        ([], 1),
        ([[]], 1),
        ([[[5, 3]]], 1),
        ([[[5, 3]]], 3),
        ([[[5, 3]]], 4),
        ([[[1, 2], [4, 1]]], 2),
        ([[[1, 2], [4, 1]]], 3),
        ([[[1, 2], [4, 1]]], 4),
        ([[[1, 2], [4, 1]], [[2, 3], [4, 2]]], 4),
        ([[[1, 2], [4, 1]], [[2, 3], [4, 2]]], 6),
        ([[[1, 2], [4, 1]], [[2, 3], [4, 2]]], 9),
        ([[[1, 2], [4, 1]], [[2, 3], [4, 2]]], 10),
        ([[[7, 2]], [[7, 3]]], 5),
        ([[[7, 2]], [[7, 3]]], 6),
        ([[[-5, 2], [3, 1]]], 2),
        ([[[-5, 2], [3, 1]]], 3),
        ([[[-5, 2], [3, 1]]], 4),
        ([[[9, 1000]]], 1000),
        ([[[9, 1000]]], 1001),
        ([[[1, 1]], [[1, 1]], [[1, 1]]], 3),
        ([[[1, 1]], [[1, 1]], [[1, 1]]], 4),
        ([[[1, 1], [2, 1]], [[2, 1], [3, 1]]], 3),
        ([[[1, 1], [2, 1]], [[2, 1], [3, 1]]], 4),
        ([[[1, 1], [2, 1]], [[2, 1], [3, 1]]], 5),
        ([[[10, 1]], [[20, 1]], [[30, 1]]], 2),
    ]

    for _ in range(15):
        streams = []
        total = 0
        for _ in range(rng.randint(1, 3)):
            length = rng.randint(0, 3)
            values = rng.sample(range(1, 7), length)
            stream = [[v, rng.randint(1, 3)] for v in values]
            total += sum(w for _, w in stream)
            streams.append(stream)
        k = rng.randint(1, total + 2)
        cases.append((streams, k))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        streams = []
        total = 0
        for _ in range(40):
            values = rng.sample(range(1, 2_000_000), 500)
            stream = [[v, rng.randint(1, 1_000_000_000)] for v in values]
            total += sum(w for _, w in stream)
            streams.append(stream)
        k = rng.randint(1, total + 1)
        cases.append((streams, k))
    return cases
