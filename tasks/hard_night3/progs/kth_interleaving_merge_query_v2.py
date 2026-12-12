SPEC = '''
kth_interleaving_merge_query_v2(k, streams, labels, queries)

You are given k sorted online streams. streams[i] is a nondecreasing list of integers. labels[i] is a nonnegative integer xor label for stream i.

For a query (i, v):
- Consider every element a in streams[i] whose xor with labels[i], namely a ^ labels[i], is at least v.
- Among those elements, find the kth smallest element, using 1-based indexing.
- Return that element, or -1 if fewer than k such elements exist.

Return a list of integers, one per query, in the same order as queries.

Rules:
- k >= 1.
- streams has exactly k lists; each list is nondecreasing.
- labels has exactly k nonnegative integers.
- queries is a list of (i, v) with 0 <= i < k and v >= 0.
- Values and labels are nonnegative integers.
- The kth element is 1-based.
- The xor condition is (a ^ labels[i]) >= v.

Input size limits:
- k up to 100.
- Each stream length up to 5000.
- queries length up to 5000.
- Values and labels up to 10^9.
- The solution must handle the largest sizes in about a second.

Worked example:
k = 2
streams = [[1, 4, 8], [2, 5, 9]]
labels = [3, 6]
queries = [(0, 1), (1, 2), (0, 10)]
Return [4, 5, -1].
'''

ENTRY = "kth_interleaving_merge_query_v2"

def brute(k, streams, labels, queries):
    answers = []
    for i, v in queries:
        chosen = [a for a in streams[i] if (a ^ labels[i]) >= v]
        chosen.sort()
        if len(chosen) >= k:
            answers.append(chosen[k - 1])
        else:
            answers.append(-1)
    return answers

def gen_small(rng):
    cases = [
        (1, [[]], [0], [(0, 0)]),
        (1, [[5]], [0], [(0, 0)]),
        (2, [[1, 1, 2], [3, 3]], [0, 0], [(0, 0), (1, 0)]),
        (2, [[7, 7], [7, 7]], [0, 0], [(0, 0)]),
        (3, [[10**9], [10**9], [10**9]], [0, 0, 0], [(0, 0)]),
        (2, [[0, 0, 0], [1]], [1, 1], [(0, 0), (1, 0)]),
        (4, [[2, 4], [1, 3], [5], [6, 7]], [1, 2, 3, 4], [(0, 0), (1, 0), (2, 0), (3, 0)]),
        (2, [[9, 8], [4]], [0, 0], [(0, 0)]),
    ]
    while len(cases) < 25:
        k = rng.randint(1, 4)
        streams = []
        for _ in range(k):
            n = rng.randint(0, 5)
            streams.append(sorted(rng.randint(0, 20) for _ in range(n)))
        labels = [rng.randint(0, 15) for _ in range(k)]
        q = rng.randint(0, 6)
        queries = [(rng.randrange(k), rng.randint(0, 15)) for _ in range(q)]
        cases.append((k, streams, labels, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        k = 100
        streams = []
        for _ in range(k):
            streams.append(sorted(rng.sample(range(1, 10**9), 5000)))
        labels = [rng.randint(0, 10**9) for _ in range(k)]
        queries = [(rng.randrange(k), rng.randint(0, 10**9)) for _ in range(5000)]
        cases.append((k, streams, labels, queries))
    return cases
