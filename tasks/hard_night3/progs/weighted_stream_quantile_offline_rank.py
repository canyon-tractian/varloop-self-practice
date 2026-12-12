import random

SPEC = r'''
Task: weighted_stream_quantile_offline_rank(streams, k)

Input:
- streams: a list of streams. Each stream is a list of [value, weight] pairs.
- value is an int in [1, 10**9]. weight is a positive int.
- Within each stream, values are nondecreasing. Streams may be empty.
- k is a positive int.

Output:
- Return the smallest value v such that the sum of weights of all pairs with value <= v is at least k.
- If k <= 0, streams is empty or all streams are empty, or k exceeds the total weight, return None.
- Otherwise return that value as an int.

Rules:
- Elements with equal values are tied and are counted together.
- The function must not modify its inputs.
- Input limits: at most 40 streams; at most 150000 pairs total; values at most 10**9; weights are positive ints; k is a positive int. The solution must handle the largest inputs in about a second.

Worked example:
streams = [ [[1, 2], [3, 1]], [[2, 3], [3, 2]] ]
k = 4
Cumulative weights by value: value 1 -> 2, value 2 -> 5, value 3 -> 8. Since 2 < 4 <= 5, return 2.
'''

ENTRY = "weighted_stream_quantile_offline_rank"

def brute(streams, k):
    if k <= 0:
        return None
    items = []
    for stream in streams:
        for value, weight in stream:
            items.append((value, weight))
    if not items:
        return None
    total = sum(weight for _, weight in items)
    if k > total:
        return None
    for value in sorted({value for value, _ in items}):
        cumulative = sum(weight for v, weight in items if v <= value)
        if cumulative >= k:
            return value
    return None

def gen_small(rng):
    return [
        ([], 1),
        ([[]], 1),
        ([[[5, 3]]], 1),
        ([[[5, 3]]], 3),
        ([[[5, 3]]], 4),
        ([[[5, 3]]], 0),
        ([[[1, 2], [1, 4]]], 3),
        ([[[1, 2], [2, 5]]], 2),
        ([[[1, 2], [2, 5]]], 3),
        ([[[1, 2], [2, 5]]], 7),
        ([[[1, 2], [2, 5]]], 8),
        ([[[1, 1], [3, 1]], [[2, 1], [3, 1]]], 3),
        ([[[1, 5]], [[1, 5]]], 6),
        ([[[10, 1], [20, 1]], [[10, 1], [30, 1]]], 2),
        ([[[10, 1], [20, 1]], [[10, 1], [30, 1]]], 3),
        ([[[100, 1]], [[1, 1]]], 1),
        ([[[1, 10], [2, 1]]], 11),
        ([[[1, 10], [2, 1]]], 10),
        ([[[1, 1], [2, 1], [3, 1]]], 2),
        ([[[1, 1], [2, 1], [3, 1]]], 4),
        ([[[7, 2]]], 2),
        ([[[7, 2]]], 1),
        ([[[5, 1], [5, 1], [9, 1]]], 2),
        ([[[5, 1], [5, 1], [9, 1]]], 3),
        ([[[5, 1], [5, 1], [9, 1]]], 4),
        ([[[1, 100]]], 100),
        ([[[1, 100]]], 101),
        ([[[1, 1], [2, 1], [3, 1], [4, 1]]], 3),
        ([[[1, 1], [2, 1], [3, 1], [4, 1]]], 5),
        ([[[1, 1], [2, 1], [3, 1], [4, 1]]], 4),
        ([[[10**9, 10**9]]], 10**9),
        ([[[10**9, 10**9]]], 10**9 + 1),
        ([[[1, 1]]], -1),
    ]

def gen_large(rng):
    tuples = []
    for _ in range(3):
        m = 40
        per = 3750
        streams = []
        for _ in range(m):
            values = [rng.randint(1, 10**9) for _ in range(per)]
            values.sort()
            stream = [[value, rng.randint(1, 1000)] for value in values]
            streams.append(stream)
        total = sum(weight for stream in streams for _, weight in stream)
        k = total // 2 + 1
        tuples.append((streams, k))
    return tuples
