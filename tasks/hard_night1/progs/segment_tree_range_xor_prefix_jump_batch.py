import random

SPEC = '''
segment_tree_range_xor_prefix_jump_batch

Signature:
segment_tree_range_xor_prefix_jump_batch(a, updates, queries)

Inputs:
- a: list of n nonnegative integers. n may be 0. Each a[i] is an integer in [0, 2^20 - 1].
- updates: list of (index, value) pairs applied in order. Each update performs a[index] ^= value, i.e. bitwise xor assignment. index is valid. value is in [0, 2^20 - 1].
- queries: list of (left, right, offset). left and right are 0-based inclusive indices with 0 <= left <= right < n. offset is in [0, 2^20 - 1].

After the updates are applied, define prefix_xor(i) for 0 <= i < n as:
prefix_xor(i) = a[0] ^ a[1] ^ ... ^ a[i]

For each query, return the leftmost index i in [left, right] such that prefix_xor(i) == offset. If no such index exists, return -1.

Return value:
A list of integers, one per query, in query order.

Limits:
n <= 200000; len(updates) <= 200000; len(queries) <= 200000. A solution must handle the largest sizes in about one second.

Worked example:
a = [1, 2, 3]
updates = [(1, 1)]  # a becomes [1, 3, 3]
queries = [(0, 2, 0), (0, 2, 2), (1, 2, 1)]
prefix_xor after update: p[0] = 1, p[1] = 1 ^ 3 = 2, p[2] = 1 ^ 3 ^ 3 = 1.
For (0, 2, 0): no prefix_xor equals 0, so return -1.
For (0, 2, 2): leftmost i with prefix_xor(i) == 2 is i = 1, so return 1.
For (1, 2, 1): prefix_xor(1) = 2 and prefix_xor(2) = 1, so return 2.
Return [-1, 1, 2].
'''

ENTRY = "segment_tree_range_xor_prefix_jump_batch"


def brute(a, updates, queries):
    arr = list(a)
    for index, value in updates:
        arr[index] ^= value

    prefix = []
    acc = 0
    for x in arr:
        acc ^= x
        prefix.append(acc)

    answers = []
    for left, right, offset in queries:
        found = -1
        for i in range(left, right + 1):
            if prefix[i] == offset:
                found = i
                break
        answers.append(found)
    return answers


def gen_small(rng):
    cases = [
        ([], [], []),
        ([5], [], [(0, 0, 5)]),
        ([5], [], [(0, 0, 0)]),
        ([0], [], [(0, 0, 0)]),
        ([1, 1], [], [(0, 1, 0)]),
        ([1, 1], [], [(0, 1, 1)]),
        ([3, 3, 3], [], [(0, 2, 3)]),
        ([7, 7, 7, 7], [], [(0, 3, 0)]),
        ([1, 0, 0], [], [(0, 2, 1)]),
        ([2 ** 20 - 1], [], [(0, 0, 2 ** 20 - 1)]),
        ([0, 0, 0], [], [(0, 2, 0)]),
        ([1, 2], [(0, 3)], [(0, 1, 0)]),
        ([1, 2, 3, 4], [(2, 1)], [(0, 3, 0), (0, 3, 1), (1, 3, 2)]),
        ([9, 9, 9, 9, 9], [(0, 9), (4, 9)], [(0, 4, 0), (0, 4, 9)]),
        ([4, 5, 6, 7], [(1, 7), (3, 7)], [(0, 3, 4), (1, 2, 3), (2, 3, 1)]),
        ([2, 3, 1, 2, 3], [(2, 2)], [(0, 4, 0), (0, 4, 3), (2, 4, 3)]),
    ]

    for _ in range(35):
        n = rng.randint(0, 5)
        a = [rng.randint(0, 7) for _ in range(n)]
        updates = []
        for _ in range(rng.randint(0, 3)):
            if n:
                updates.append((rng.randrange(n), rng.randint(0, 7)))
        queries = []
        for _ in range(rng.randint(0, 4)):
            if n:
                left = rng.randrange(n)
                right = rng.randint(left, n - 1)
                queries.append((left, right, rng.randint(0, 7)))
        cases.append((a, updates, queries))

    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        a = [rng.randint(0, 2 ** 20 - 1) for _ in range(n)]
        updates = [(rng.randrange(n), rng.randint(0, 2 ** 20 - 1)) for _ in range(200000)]
        queries = []
        for _ in range(200000):
            left = rng.randrange(n)
            right = rng.randint(left, n - 1)
            queries.append((left, right, rng.randint(0, 2 ** 20 - 1)))
        cases.append((a, updates, queries))
    return cases
