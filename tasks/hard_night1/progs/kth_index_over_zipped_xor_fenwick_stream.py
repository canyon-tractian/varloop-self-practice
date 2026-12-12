import random

SPEC = '''kth_index_over_zipped_xor_fenwick_stream(streams, weights, queries)

You are given m integer streams. Stream i (0-based) is sorted by key k_i(v) = v XOR i: for consecutive values v, u in streams[i], (v XOR i) <= (u XOR i). weights[i] is a positive integer.

Build the zipped array A by scanning t = 0, 1, ... and, for each t, appending the t-th value of every stream that has at least t+1 elements, in stream order. Each appended element has key = value XOR stream_index, weight = weights[stream_index], and a global index equal to its position in A (0-based).

For each query (l, r, k), consider A[l:r+1]. Expand each element according to its weight, sort the expanded multiset by (key, global_index), and return the global_index of the kth element (1-based).

Return a list of ints, one per query, in query order.

Limits: 1 <= len(streams) <= 10; 0 <= len(streams[i]) <= 4000; sum(len(streams[i])) <= 40000; values are integers 0 <= v < 2^31; weights are integers 1 <= w <= 50; len(queries) <= 3000; 0 <= l <= r < len(A); 1 <= k <= sum of weights in A[l:r+1]. A solution must handle the largest inputs in about a second.

Example: streams=[[1,4],[3,2]], weights=[2,3], queries=[(0,3,5),(0,1,4)] returns [1,1].'''

ENTRY = "kth_index_over_zipped_xor_fenwick_stream"

def brute(streams, weights, queries):
    m = len(streams)
    length = 0
    for stream in streams:
        if len(stream) > length:
            length = len(stream)
    a = []
    for t in range(length):
        for i in range(m):
            if t < len(streams[i]):
                value = streams[i][t]
                a.append((value ^ i, weights[i], len(a)))
    answers = []
    for l, r, k in queries:
        expanded = []
        for idx in range(l, r + 1):
            key, weight, _ = a[idx]
            for _ in range(weight):
                expanded.append((key, idx))
        expanded.sort(key=lambda item: (item[0], item[1]))
        answers.append(expanded[k - 1][1])
    return answers

def gen_small(rng):
    cases = [
        ([[]], [1], []),
        ([[7]], [3], [(0, 0, 1), (0, 0, 3)]),
        ([[7], [9]], [1, 2], [(0, 1, 1), (0, 1, 2), (0, 1, 3)]),
        ([[1, 2], [3, 4]], [1, 1], [(0, 3, 1), (0, 3, 2), (0, 3, 3), (0, 3, 4)]),
        ([[0, 2147483647]], [2], [(0, 1, 1), (0, 1, 2), (0, 1, 3), (0, 1, 4)]),
        ([[1], [], [2]], [2, 5, 3], [(0, 1, 1), (0, 1, 4), (0, 1, 5)]),
        ([[5, 6], [7]], [4, 1], [(0, 2, 1), (0, 2, 5), (0, 2, 6)]),
        ([[5], [4]], [1, 1], [(0, 1, 1), (0, 1, 2)]),
        ([[1, 2, 3]], [1], [(1, 2, 1), (1, 2, 2)]),
        ([[4]], [5], [(0, 0, 5)]),
    ]
    for _ in range(18):
        m = rng.randint(1, 3)
        streams = []
        weights = []
        for i in range(m):
            n = rng.randint(0, 3)
            keys = sorted(rng.sample(range(0, 8), n))
            streams.append([key ^ i for key in keys])
            weights.append(rng.randint(1, 3))
        a = []
        length = 0
        for stream in streams:
            if len(stream) > length:
                length = len(stream)
        for t in range(length):
            for i in range(m):
                if t < len(streams[i]):
                    a.append((streams[i][t] ^ i, weights[i]))
        queries = []
        if a:
            for _ in range(rng.randint(1, 3)):
                l = rng.randint(0, len(a) - 1)
                r = rng.randint(l, len(a) - 1)
                total = 0
                for idx in range(l, r + 1):
                    total += a[idx][1]
                queries.append((l, r, rng.randint(1, total)))
        cases.append((streams, weights, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        m = 10
        stream_length = 4000
        streams = []
        weights = []
        for i in range(m):
            keys = sorted(rng.sample(range(0, 100000), stream_length))
            streams.append([key ^ i for key in keys])
            weights.append(rng.randint(1, 50))
        a = []
        for t in range(stream_length):
            for i in range(m):
                a.append((streams[i][t] ^ i, weights[i]))
        n = len(a)
        prefix = [0] * (n + 1)
        for idx in range(n):
            prefix[idx + 1] = prefix[idx] + a[idx][1]
        queries = []
        for _ in range(3000):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            total = prefix[r + 1] - prefix[l]
            queries.append((l, r, rng.randint(1, total)))
        cases.append((streams, weights, queries))
    return cases
