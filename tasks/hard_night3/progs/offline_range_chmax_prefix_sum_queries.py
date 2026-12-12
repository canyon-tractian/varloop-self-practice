import random

SPEC = '''
offline_range_chmax_prefix_sum_queries(a, ops, queries)

You are given an integer array a of length n (0-based), a list of m range chmax operations ops, and a list of q prefix-sum queries queries.

Each operation in ops is a tuple (l, r, v), where 0 <= l <= r < n and v is an integer. Applying the operation to the current array means: for every index i with l <= i <= r, set current[i] = max(current[i], v). Operations are applied in the order given.

Each query in queries is an integer index q with 0 <= q < n. The answer to that query is sum(current[0..q]) after all operations have been applied.

Return a list of integers, one answer per query, in the same order as queries.

Input size limits: n, m, and len(queries) are each at most 200000. Values of a, v, and the final array are integers in [-10^9, 10^9]. The solution must handle the largest sizes in about one second.

Worked example:
a = [1, 2, 3, 4]
ops = [(0, 2, 10), (1, 3, 5)]
queries = [0, 2, 3]
After operations, current = [10, 10, 10, 5].
Prefix sums are [10, 20, 30, 35].
Return [10, 30, 35].
'''

ENTRY = "offline_range_chmax_prefix_sum_queries"


def brute(a, ops, queries):
    current = list(a)
    for l, r, v in ops:
        for i in range(l, r + 1):
            if v > current[i]:
                current[i] = v
    answers = []
    for q in queries:
        answers.append(sum(current[:q + 1]))
    return answers


def gen_small(rng):
    cases = [
        ([], [], []),
        ([5], [], [0]),
        ([1, 2, 3], [(0, 2, 10)], [0, 1, 2]),
        ([5, 5, 5], [(0, 1, 5), (1, 2, 5)], [0, 1, 2]),
        ([10**9, 0], [(0, 1, 0)], [0, 1]),
        ([-10**9, -10**9], [(0, 1, -5)], [0, 1]),
        ([7], [(0, 0, 3)], [0]),
        ([7], [(0, 0, 9)], [0]),
        ([3, 1, 4, 1, 5], [(1, 3, 9)], [0, 2, 4]),
        ([2, 2, 2, 2], [(0, 3, 1)], [0, 3]),
        ([4, 8, 15, 16], [(0, 1, 20), (2, 3, 20)], [0, 1, 2, 3]),
        ([1, 2, 3, 4, 5], [(0, 4, 2), (1, 3, 4)], [0, 2, 4]),
    ]
    for _ in range(25):
        n = rng.randint(0, 6)
        a = [rng.randint(-10, 10) for _ in range(n)]
        m = rng.randint(0, 5)
        ops = []
        for _ in range(m):
            if n == 0:
                break
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            v = rng.randint(-10, 10)
            ops.append((l, r, v))
        q = rng.randint(0, 4)
        queries = [rng.randint(0, n - 1) for _ in range(q)] if n > 0 else []
        cases.append((a, ops, queries))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        a = [rng.randint(-10**9, 10**9) for _ in range(n)]
        m = 200000
        ops = []
        for _ in range(m):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            v = rng.randint(-10**9, 10**9)
            ops.append((l, r, v))
        q = 200000
        queries = [rng.randint(0, n - 1) for _ in range(q)]
        cases.append((a, ops, queries))
    return cases
