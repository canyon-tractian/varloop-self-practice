import random

SPEC = '''
stabbing_interval_count_with_xor_labels

Signature:
    stabbing_interval_count_with_xor_labels(intervals, queries)

Input:
    intervals: list of (l, r, label), where l <= r are integers and label is a nonnegative integer.
    queries: list of (p, forbidden), where p is an integer and forbidden is a list of nonnegative integers.

Meaning:
    An interval stabs p when l <= p <= r.
    For a query (p, forbidden), count intervals that stab p and whose label xor p is NOT in forbidden.
    Return a list of integers, one for each query, in query order.

Limits:
    1 <= len(intervals) <= 20000
    1 <= len(queries) <= 1000
    0 <= len(forbidden) <= 100
    0 <= l, r, p <= 102000
    0 <= label, forbidden values <= 1048575
    The solution must handle the largest sizes in about one second.

Example:
    intervals = [(1, 10, 5), (3, 20, 7), (5, 15, 9)]
    queries = [(5, [0])]
    Returns [2]
    Explanation: interval 1 stabs 5 but 5 xor 5 = 0 is forbidden, so it is excluded.
    Intervals 2 and 3 stab 5 and their xor values are 2 and 12, so the count is 2.
'''

ENTRY = "stabbing_interval_count_with_xor_labels"


def brute(intervals, queries):
    answers = []
    for p, forbidden in queries:
        forb = set(forbidden)
        count = 0
        for l, r, label in intervals:
            if l <= p <= r and ((label ^ p) not in forb):
                count += 1
        answers.append(count)
    return answers


def gen_small(rng):
    cases = [
        ([], []),
        ([], [(5, [])]),
        ([(1, 10, 0)], [(5, [])]),
        ([(1, 10, 0)], [(0, [])]),
        ([(1, 10, 0)], [(1, [])]),
        ([(1, 10, 0)], [(10, [])]),
        ([(1, 10, 5)], [(5, [0])]),
        ([(1, 10, 5)], [(5, [1])]),
        ([(1, 10, 5), (1, 10, 5)], [(5, [0])]),
        ([(1, 10, 5), (1, 10, 6)], [(5, [0])]),
        ([(1, 10, 0), (2, 3, 0)], [(2, [0])]),
        ([(1, 10, 7)], [(5, [2, 3, 4])]),
        ([(1, 10, 7)], [(5, [2])]),
        ([(1, 10, 0), (2, 3, 0), (4, 5, 0)], [(3, [0])]),
        ([(0, 0, 9)], [(0, [9])]),
        ([(0, 0, 9)], [(0, [8])]),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 4)
        m = rng.randint(0, 3)
        intervals = []
        for _ in range(n):
            l = rng.randint(0, 5)
            r = l + rng.randint(0, 5)
            label = rng.randint(0, 7)
            intervals.append((l, r, label))
        queries = []
        for _ in range(m):
            p = rng.randint(-1, 6)
            k = rng.randint(0, 2)
            forbidden = [rng.randint(0, 7) for _ in range(k)]
            queries.append((p, forbidden))
        cases.append((intervals, queries))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        intervals = []
        for _ in range(20000):
            l = rng.randint(0, 100000)
            r = l + rng.randint(0, 2000)
            label = rng.randint(0, 1048575)
            intervals.append((l, r, label))
        queries = []
        for _ in range(1000):
            p = rng.randint(0, 102000)
            forbidden = [rng.randint(0, 1048575) for _ in range(100)]
            queries.append((p, forbidden))
        cases.append((intervals, queries))
    return cases
