SPEC = '''
offline_stabbing_xor_rank_select

Signature:
offline_stabbing_xor_rank_select(intervals, weights, queries, k)

Given n intervals and n integer weights, and m offline point queries, compute for each query point x the kth smallest weight among the intervals that stab x.

Definitions:
- intervals is a list of n lists [l, r], with 0 <= l <= r <= 10^9.
- weights is a list of n integers, 0 <= weights[i] <= 2^20 - 1.
- queries is a list of m integers, 0 <= x <= 10^9.
- k is an integer, 1 <= k <= 1000.
- An interval i stabs x iff intervals[i][0] <= x <= intervals[i][1].
- For query x, let S(x) be the list of weights of all intervals stabbing x.
- If |S(x)| < k, the answer for x is -1.
- Otherwise let v(x) be the kth smallest element of S(x), using 1-based rank.
- The answer for x is v(x) XOR |S(x)|.

Return a list of m integers, one answer per query, in the same order as queries.

Input size limits:
- 1 <= n <= 20000, 1 <= m <= 20000.
- 1 <= k <= 1000.
- Weights are 20-bit integers.
- Coordinates are integers from 0 to 10^9.
- The solution must handle the largest sizes in about one second.

Worked example:
intervals = [[1, 10], [5, 20], [15, 30]]
weights = [3, 1, 2]
queries = [7, 25]
k = 2

For x = 7, intervals 0 and 1 stab x, so S(x) = [3, 1]. The 2nd smallest weight is 3 and |S(x)| = 2, so the answer is 3 XOR 2 = 1.
For x = 25, only interval 2 stabs x, so |S(x)| = 1 < k and the answer is -1.

Return [1, -1].
'''

ENTRY = "offline_stabbing_xor_rank_select"

def brute(intervals, weights, queries, k):
    answers = []
    for x in queries:
        stabbed = [weights[i] for i, interval in enumerate(intervals)
                   if interval[0] <= x <= interval[1]]
        if len(stabbed) < k:
            answers.append(-1)
            continue
        stabbed.sort()
        v = stabbed[k - 1]
        answers.append(v ^ len(stabbed))
    return answers

def gen_small(rng):
    tuples = [
        ([], [], [], 1),
        ([], [], [5], 1),
        ([[0, 10]], [7], [5], 1),
        ([[0, 10]], [7], [5], 2),
        ([[0, 10], [5, 15]], [3, 3], [7], 1),
        ([[0, 10], [5, 15]], [3, 3], [7], 2),
        ([[0, 10], [5, 15]], [3, 3], [7], 3),
        ([[0, 10]], [0], [0], 1),
        ([[0, 10]], [1048575], [10], 1),
        ([[0, 10]], [5], [-1], 1),
        ([[0, 10]], [5], [11], 1),
        ([[0, 10], [0, 10]], [1, 2], [5], 1),
        ([[0, 10], [0, 10]], [1, 2], [5], 2),
        ([[0, 10], [0, 10]], [1, 2], [5], 3),
        ([[0, 10], [20, 30]], [9, 8], [25], 1),
        ([[0, 10], [20, 30]], [9, 8], [15], 1),
        ([[0, 10], [0, 10], [0, 10]], [4, 1, 2], [5], 2),
        ([[0, 10], [0, 10], [0, 10]], [4, 1, 2], [5], 3),
        ([[0, 10], [0, 10], [0, 10]], [4, 1, 2], [5], 4),
        ([[0, 10]], [5], [0, 10, 5], 1),
        ([[0, 10]], [5], [0, 10, 5], 2),
        ([[0, 10], [0, 10]], [1, 2], [0, 10, 5], 2),
        ([[0, 10], [0, 10]], [1, 2], [0, 10, 5], 3),
        ([[0, 10], [0, 10]], [1, 2], [0, 10, 5], 1),
        ([[0, 10], [0, 10], [0, 10]], [7, 7, 7], [5], 2),
        ([[0, 10], [0, 10], [0, 10]], [7, 7, 7], [5], 3),
        ([[0, 10], [0, 10], [0, 10]], [7, 7, 7], [5], 4),
    ]
    for _ in range(10):
        n = rng.randint(0, 4)
        intervals = []
        weights = []
        for _ in range(n):
            l = rng.randint(0, 10)
            r = l + rng.randint(0, 10)
            intervals.append([l, r])
            weights.append(rng.randint(0, 20))
        m = rng.randint(0, 5)
        queries = [rng.randint(0, 15) for _ in range(m)]
        k = rng.randint(1, 5)
        tuples.append((intervals, weights, queries, k))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 20000
        m = 20000
        intervals = []
        weights = []
        for _ in range(n):
            l = rng.randint(0, 999000000)
            r = l + rng.randint(0, 1000)
            intervals.append([l, r])
            weights.append(rng.randint(0, 2 ** 20 - 1))
        queries = [rng.randint(0, 10 ** 9) for _ in range(m)]
        k = 100
        tuples.append((intervals, weights, queries, k))
    return tuples
