SPEC = '''
range_majority_with_xor_budget(a, queries) -> list[bool]

Given an array `a` of integers and a list of interval queries, determine for each query whether some value occurs more than half of the interval elements and whose xor with the query offset matches a target.

Signature:
    range_majority_with_xor_budget(a, queries) -> list[bool]

Arguments:
    a: list[int], length n.
    queries: list of tuples (l, r, offset, target).
        l and r are 0-based inclusive indices into a, with 0 <= l <= r < n.
        offset and target are non-negative integers.

For each query (l, r, offset, target), consider the subarray a[l:r+1].
Return True if and only if there exists an integer value x such that:
    1. the number of indices i in [l, r] with a[i] == x is strictly greater than (r - l + 1) / 2, and
    2. (x ^ offset) == target.
Otherwise return False.

Return a list of booleans, one for each query, in the same order as `queries`.

Input size limits:
    0 <= n <= 100000
    0 <= len(queries) <= 100000
    0 <= a[i] < 2**30
    0 <= offset, target < 2**30
    The solution must handle the largest sizes in about one second.

Worked example:
    a = [1, 1, 1, 2, 3]
    queries = [(0, 4, 1, 0), (0, 4, 1, 1)]
    return [True, False]

    Explanation:
    For (0, 4, 1, 0), value 1 occurs 3 times in 5 elements, which is more than 5/2, and 1 ^ 1 == 0, so the answer is True.
    For (0, 4, 1, 1), value 1 has 1 ^ 1 == 0, not 1; the other values do not occur more than half, so the answer is False.
'''

ENTRY = "range_majority_with_xor_budget"


def brute(a, queries):
    answers = []
    for l, r, offset, target in queries:
        sub = a[l:r + 1]
        if not sub:
            answers.append(False)
            continue
        counts = {}
        for x in sub:
            counts[x] = counts.get(x, 0) + 1
        half = len(sub) / 2
        found = False
        for x, count in counts.items():
            if count > half and ((x ^ offset) == target):
                found = True
                break
        answers.append(found)
    return answers


def gen_small(rng):
    cases = [
        ([], []),
        ([7], [(0, 0, 0, 7)]),
        ([7], [(0, 0, 0, 8)]),
        ([1, 1], [(0, 1, 0, 1)]),
        ([1, 2], [(0, 1, 0, 1)]),
        ([1, 1, 2], [(0, 2, 0, 1)]),
        ([1, 2, 3], [(0, 2, 0, 1)]),
        ([5, 5, 5, 5, 9], [(0, 4, 5, 0)]),
        ([5, 5, 5, 5, 9], [(0, 4, 5, 1)]),
        ([0, 0, 0, 1], [(0, 3, 0, 0)]),
        ([2**30 - 1, 2**30 - 1, 2**30 - 1, 0], [(0, 3, 2**30 - 1, 0)]),
        ([2**30 - 1, 0], [(0, 1, 2**30 - 1, 2**30 - 1)]),
        ([3, 3, 4, 4], [(0, 3, 7, 4)]),
        ([3, 3, 4, 4], [(0, 3, 0, 3)]),
        ([9, 9, 9, 9, 9, 9], [(0, 5, 9, 9)]),
        ([9, 9, 9, 9, 9, 9], [(0, 5, 9, 0)]),
        ([2, 2, 2, 2, 2, 2, 2], [(0, 6, 3, 1)]),
        ([2, 2, 2, 2, 2, 2, 2], [(0, 6, 3, 2)]),
        ([4, 4, 4, 4, 4, 4, 4, 4], [(0, 7, 4, 0)]),
        ([4, 4, 4, 4, 4, 4, 4, 4], [(0, 7, 4, 1)]),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 6)
        a = [rng.randint(0, 4) for _ in range(n)]
        queries = []
        if n > 0:
            for _ in range(rng.randint(0, 4)):
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                queries.append((l, r, rng.randint(0, 4), rng.randint(0, 4)))
        cases.append((a, queries))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 100000
        a = [rng.randint(0, 10**6) for _ in range(n)]
        queries = []
        for _ in range(100000):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            queries.append((l, r, rng.randint(0, 2**30 - 1), rng.randint(0, 2**30 - 1)))
        cases.append((a, queries))
    return cases
