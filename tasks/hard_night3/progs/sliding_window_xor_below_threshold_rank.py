import random

SPEC = '''
sliding_window_xor_below_threshold_rank(stream, window_size, threshold)

Given a stream of nonnegative integers, a positive window_size, and a nonnegative threshold, compute, for every time step i from 0 to len(stream)-1, the number of earlier positions j in the current window at time i such that prefix_xor(stream, j) < threshold.

Definitions:
- prefix_xor(stream, j) = stream[0] XOR stream[1] XOR ... XOR stream[j].
- At time i, the current window contains indices max(0, i - window_size + 1) through i.
- Earlier positions in that window are indices max(0, i - window_size + 1) through i - 1.
- The count is the number of those earlier positions j for which prefix_xor(stream, j) is strictly below threshold.
- Return a list of length len(stream), where element i is that count.

Limits:
- 0 <= len(stream) <= 300000.
- 1 <= window_size <= 5000.
- 0 <= threshold <= 2**31 - 1.
- 0 <= stream[i] <= 2**31 - 1.
- A solution must handle the largest sizes in about a second.

Worked example:
stream = [1, 2, 3], window_size = 2, threshold = 2
prefix_xor values are [1, 3, 0].
At i=0: count 0.
At i=1: earlier j=0, prefix_xor=1 < 2, count 1.
At i=2: window starts at j=1, earlier j=1, prefix_xor=3, count 0.
Return [0, 1, 0].
'''

ENTRY = "sliding_window_xor_below_threshold_rank"

def brute(stream, window_size, threshold):
    prefix = []
    acc = 0
    for x in stream:
        acc ^= x
        prefix.append(acc)

    out = []
    n = len(stream)
    for i in range(n):
        start = max(0, i - window_size + 1)
        count = 0
        for j in range(start, i):
            if prefix[j] < threshold:
                count += 1
        out.append(count)
    return out

def gen_small(rng):
    cases = [
        ([], 1, 5),
        ([5], 1, 10),
        ([5], 10, 10),
        ([5, 6], 10, 100),
        ([0, 0, 0], 2, 0),
        ([1, 1], 2, 1),
        ([1, 1], 2, 2),
        ([7, 7, 7], 3, 7),
        ([3, 5, 2], 2, 4),
        ([9, 9, 9, 9, 9], 3, 10),
        ([4, 4], 2, 4),
        ([8, 8, 8], 1, 9),
        ([2, 3, 1], 3, 0),
        ([1, 1, 1, 1], 4, 1),
    ]
    for _ in range(20):
        n = rng.randint(0, 6)
        stream = [rng.randint(0, 15) for _ in range(n)]
        window_size = rng.randint(1, 5)
        threshold = rng.randint(0, 15)
        cases.append((stream, window_size, threshold))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 300000
        stream = [rng.randint(0, 2**31 - 1) for _ in range(n)]
        window_size = 5000
        threshold = rng.randint(0, 2**31 - 1)
        cases.append((stream, window_size, threshold))
    return cases
