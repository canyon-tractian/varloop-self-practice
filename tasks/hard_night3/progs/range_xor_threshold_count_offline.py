SPEC = '''
range_xor_threshold_count_offline(a, queries)

Given a list a of n integers and a list queries of inclusive 0-based interval queries (l, r, t), return a list of integers.

For each query (l, r, t), consider every subarray a[i:j + 1] such that l <= i <= j <= r. Compute the bitwise xor of that subarray. Count how many such subarray xors are strictly below t. Return the counts in the same order as queries.

Rules:
- a may be empty.
- If l > r, or the query is outside the valid range, count 0.
- xor is the bitwise xor of the subarray elements.
- The threshold comparison is strict: xor < t.
- Return a plain list of ints, one per query.
- Input size limits: 0 <= n <= 200000, 0 <= len(queries) <= 20000, 0 <= a[i] < 2^31, 0 <= t < 2^31.
- The solution must handle the largest sizes in about a second.

Worked example:
a = [1, 2, 3]
queries = [(0, 2, 2), (0, 1, 2), (1, 2, 2)]
Return [3, 1, 1].
'''

ENTRY = "range_xor_threshold_count_offline"

def brute(a, queries):
    answers = []
    n = len(a)
    for query in queries:
        l, r, t = query
        if l > r or l < 0 or r >= n or l < 0 or r < 0:
            answers.append(0)
            continue
        count = 0
        for i in range(l, r + 1):
            acc = 0
            for j in range(i, r + 1):
                acc ^= a[j]
                if acc < t:
                    count += 1
        answers.append(count)
    return answers

def gen_small(rng):
    tuples = [
        ([], [(0, 0, 10)]),
        ([], []),
        ([5], [(0, 0, 5)]),
        ([5], [(0, 0, 6)]),
        ([0], [(0, 0, 1)]),
        ([7], [(0, 0, 0)]),
        ([1, 2, 3], [(0, 2, 2), (0, 1, 2), (1, 2, 2)]),
        ([1, 2, 3], [(0, 2, 0)]),
        ([1, 2, 3], [(0, 2, 4)]),
        ([5, 5, 5], [(0, 2, 6)]),
        ([1, 1, 1], [(0, 2, 1)]),
        ([3, 4, 5, 6], [(0, 3, 8)]),
        ([9, 8, 7, 6, 5], [(1, 3, 10), (0, 4, 3)]),
        ([2, 3, 1, 4], [(2, 2, 5), (0, 3, 2)]),
    ]
    for _ in range(15):
        n = rng.randint(0, 6)
        a = [rng.randint(0, 15) for _ in range(n)]
        q = rng.randint(0, 4)
        queries = []
        for _ in range(q):
            if n == 0:
                queries.append((0, 0, rng.randint(0, 20)))
            else:
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                queries.append((l, r, rng.randint(0, 20)))
        tuples.append((a, queries))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 200000
        a = [rng.getrandbits(31) for _ in range(n)]
        queries = []
        for _ in range(20000):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            t = rng.getrandbits(31)
            queries.append((l, r, t))
        tuples.append((a, queries))
    return tuples
