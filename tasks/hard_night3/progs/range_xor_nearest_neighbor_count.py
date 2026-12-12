SPEC = '''
range_xor_nearest_neighbor_count(arr, queries, threshold)

Given a 0-based array arr of integers and offline queries, count indices i in the inclusive range [l, r] whose xor with q is at most threshold.

Signature:
    range_xor_nearest_neighbor_count(arr, queries, threshold) -> list[int]

Arguments:
    arr: list of int, length n.
    queries: list of triples (l, r, q), where 0 <= l <= r < n.
    threshold: int.

Rules:
    For each query (l, r, q), return the number of indices i with l <= i <= r such that (arr[i] ^ q) <= threshold.
    Return one integer per query, in the same order as queries.
    0 <= arr[i], q, threshold <= 31.
    0 <= n <= 100000, 0 <= len(queries) <= 100000.
    The solution must handle the largest sizes in about one second.

Worked example:
    arr = [1, 2, 3, 4]
    queries = [(0, 3, 1), (0, 1, 2)]
    threshold = 1
    For q = 1, values with xor <= 1 are {0, 1}; only arr[0] = 1 qualifies, so the answer is 1.
    For q = 2, values with xor <= 1 are {2, 3}; arr[1] = 2 and arr[2] = 3 qualify, so the answer is 2.
    Return [1, 2].
'''

ENTRY = "range_xor_nearest_neighbor_count"

def brute(arr, queries, threshold):
    answers = []
    for l, r, q in queries:
        count = 0
        for i in range(l, r + 1):
            if (arr[i] ^ q) <= threshold:
                count += 1
        answers.append(count)
    return answers

def gen_small(rng):
    tuples = [
        ([], [], 0),
        ([7], [(0, 0, 7)], 0),
        ([7], [(0, 0, 7)], 31),
        ([7], [(0, 0, 0)], 7),
        ([7], [(0, 0, 0)], 6),
        ([0, 0, 0], [(0, 2, 0)], 0),
        ([1, 2, 3, 4], [(0, 3, 1)], 1),
        ([1, 2, 3, 4], [(0, 3, 2)], 1),
        ([5, 5, 5], [(0, 2, 5)], 0),
        ([5, 5, 5], [(0, 2, 5)], 1),
        ([0, 1, 2, 3], [(0, 3, 3)], 3),
        ([0, 1, 2, 3], [(0, 3, 3)], 2),
        ([31], [(0, 0, 31)], 31),
        ([31], [(0, 0, 0)], 31),
        ([31], [(0, 0, 0)], 30),
        ([15, 15], [(0, 1, 15)], 15),
        ([15, 15], [(0, 1, 0)], 15),
        ([15, 15], [(0, 1, 0)], 14),
        ([8, 9, 10], [(0, 2, 1)], 1),
        ([8, 9, 10], [(0, 2, 9)], 1),
        ([0, 31], [(0, 1, 31)], 31),
        ([0, 31], [(0, 1, 31)], 30),
        ([2, 3], [(0, 1, 1)], 2),
        ([2, 3], [(0, 1, 1)], 3),
        ([4, 5, 6, 7], [(0, 3, 7)], 7),
        ([4, 5, 6, 7], [(0, 3, 7)], 2),
        ([1, 2, 3, 4, 5], [(1, 3, 2)], 1),
        ([1, 2, 3, 4, 5], [(1, 3, 2)], 0),
        ([6, 7], [(0, 1, 6)], 1),
        ([6, 7], [(0, 1, 6)], 0),
    ]
    return tuples

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 100000
        m = 100000
        arr = [rng.randrange(32) for _ in range(n)]
        queries = []
        for _ in range(m):
            l = rng.randrange(n)
            r = rng.randrange(l, n)
            q = rng.randrange(32)
            queries.append((l, r, q))
        threshold = rng.randrange(32)
        cases.append((arr, queries, threshold))
    return cases
