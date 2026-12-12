SPEC = '''
rolling_xor_rank_query(stream, k, threshold)

Given a stream of nonnegative integers and a fixed window size k, report, for every
contiguous window of length k in the stream, how many window elements have xor rank
at most threshold.

Definitions:
- stream is a list of n nonnegative integers.
- k is a positive integer.
- threshold is a nonnegative integer.
- For a window S = stream[i:i+k], define the xor rank of x in S as:
    xor_rank(x, S) = |{ y in S : (x XOR y) < x }|
  where y ranges over all k elements of S, including x itself.
- The answer for that window is:
    |{ x in S : xor_rank(x, S) <= threshold }|
- Return a list of answers for windows i = 0, 1, ..., n-k, in increasing i order.
- If n < k, return [].

Limits:
- 0 <= n <= 4000
- 1 <= k <= 400
- 0 <= threshold <= 10
- 0 <= stream[i] < 2^18
- A good solution must handle the largest inputs in about one second.

Worked example:
rolling_xor_rank_query([1, 2, 3, 4], 2, 1)
Windows: [1, 2], [2, 3], [3, 4].
For [1, 2], xor_rank(1) = 1 and xor_rank(2) = 1, so the answer is 2.
For [2, 3], xor_rank(2) = 2 and xor_rank(3) = 2, so the answer is 0.
For [3, 4], xor_rank(3) = 1 and xor_rank(4) = 1, so the answer is 2.
Return [2, 0, 2].
'''

ENTRY = "rolling_xor_rank_query"

def brute(stream, k, threshold):
    n = len(stream)
    if k < 1 or n < k:
        return []
    answers = []
    for i in range(0, n - k + 1):
        window = stream[i:i + k]
        count = 0
        for x in window:
            rank = 0
            for y in window:
                if (x ^ y) < x:
                    rank += 1
            if rank <= threshold:
                count += 1
        answers.append(count)
    return answers

def gen_small(rng):
    tuples = [
        ([], 1, 0),
        ([], 5, 3),
        ([0], 1, 0),
        ([0], 1, 1),
        ([5], 1, 0),
        ([5], 1, 1),
        ([7], 2, 0),
        ([1, 2], 2, 1),
        ([1, 2], 2, 0),
        ([2, 3], 2, 1),
        ([3, 4], 2, 1),
        ([3, 3], 2, 0),
        ([3, 3], 2, 2),
        ([1, 2, 3], 3, 1),
        ([1, 2, 3], 3, 2),
        ([4, 4, 4], 3, 2),
        ([0, 0, 0], 3, 0),
        ([8, 9, 10, 11], 4, 3),
        ([1, 1, 2, 2], 2, 1),
        ([5, 5, 6, 6], 2, 1),
        ([2, 2, 3, 3], 2, 2),
        ([1, 3, 5, 7], 4, 4),
        ([0, 1, 2, 3], 2, 1),
        ([9, 8, 7, 6], 2, 1),
        ([15, 14, 13, 12], 2, 2),
    ]
    for _ in range(8):
        n = rng.randint(0, 5)
        stream = [rng.randint(0, 7) for _ in range(n)]
        k = rng.randint(1, n) if n else 1
        threshold = rng.randint(0, 3)
        tuples.append((stream, k, threshold))
    return tuples

def gen_large(rng):
    result = []
    for _ in range(3):
        n = 4000
        k = 350
        threshold = 2
        stream = [rng.randint(0, (1 << 17) - 1) for _ in range(n)]
        result.append((stream, k, threshold))
    return result
