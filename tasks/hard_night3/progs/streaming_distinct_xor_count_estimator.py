SPEC = '''
streaming_distinct_xor_count_estimator(stream, threshold)

You are given a stream of nonnegative integers and a positive integer threshold.
All masks are 22-bit integers: 0 <= x < 4194304.
A mask m is covered by a stream element a when (a & m) == m.
The frequency of m in the stream is the number of stream elements that cover m.
Return the number of masks m in [0, 4194304) whose frequency is at least threshold.
If threshold > len(stream), return 0.

Input limits: len(stream) is between 0 and 3000; threshold is a positive integer.
The largest cases have len(stream) = 3000 and require the solution to finish all three large cases in about one second.

Worked example: streaming_distinct_xor_count_estimator([5, 3], 1) returns 6, because the covered masks are {0, 1, 2, 3, 4, 5}.
'''

ENTRY = "streaming_distinct_xor_count_estimator"

def brute(stream, threshold):
    size = 1 << 22
    counts = [0] * size
    for a in stream:
        for m in range(size):
            if (a & m) == m:
                counts[m] += 1
    return sum(1 for c in counts if c >= threshold)

def gen_small(rng):
    small = [
        ([], 1),
        ([], 5),
        ([0], 1),
        ([0], 2),
        ([1], 1),
        ([1], 2),
        ([5], 1),
        ([5], 2),
        ([5, 5], 2),
        ([5, 5], 3),
        ([5, 3], 1),
        ([5, 3], 2),
        ([1, 1, 2], 2),
        ([1, 1, 2], 3),
        ([0, 0, 0], 3),
        ([4194303], 1),
        ([4194303, 0], 2),
        ([6, 3], 1),
        ([7, 5], 1),
        ([8, 9], 1),
    ]
    for _ in range(10):
        n = rng.randint(0, 3)
        stream = [rng.randint(0, 63) for _ in range(n)]
        threshold = rng.randint(1, n + 1)
        small.append((stream, threshold))
    return small

def gen_large(rng):
    cases = []
    for threshold in (1, 1500, 3000):
        stream = [rng.randint(0, (1 << 22) - 1) for _ in range(3000)]
        cases.append((stream, threshold))
    return cases
