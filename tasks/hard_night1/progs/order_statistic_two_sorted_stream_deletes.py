SPEC = '''
order_statistic_two_sorted_stream_deletes(A, B, deletes, queries)

You are given two sorted stream snapshots A and B, each a nondecreasing list of integers.
A batch of delete operations is then applied, followed by online kth-smallest queries.

Rules:
- A and B are nondecreasing lists of integers.
- deletes is a list of [side, value] operations, where side is the string "A" or "B".
  Each delete operation removes one occurrence of value from the named list, if one exists.
  If no occurrence exists, the operation is a no-op.
- After all delete operations are applied, consider the remaining elements from A and B as one multiset.
- queries is a list of positive integers k, 1-based.
- For each query k, return the kth smallest remaining element (1-based).
  If k is greater than the number of remaining elements, return None for that query.
- Return a list of the same length as queries.

Limits:
- len(A) and len(B) are at most 20000.
- len(deletes) is at most 40000.
- len(queries) is at most 40000.
- Integer values are between -1000000000 and 1000000000.
- A good solution must handle the largest sizes in about one second.

Worked example:
A = [1, 2, 2, 4]
B = [2, 3, 5]
deletes = [["A", 2], ["B", 2]]
queries = [1, 2, 3, 4, 5, 6]
After deletion: A becomes [1, 2, 4], B becomes [3, 5], so the remaining multiset is [1, 2, 3, 4, 5].
Return [1, 2, 3, 4, 5, None].
'''

ENTRY = "order_statistic_two_sorted_stream_deletes"


def brute(A, B, deletes, queries):
    rem_a = list(A)
    rem_b = list(B)

    for op in deletes:
        side, value = op
        if side == "A":
            try:
                rem_a.remove(value)
            except ValueError:
                pass
        elif side == "B":
            try:
                rem_b.remove(value)
            except ValueError:
                pass

    out = []
    for k in queries:
        combined = sorted(rem_a + rem_b)
        if 1 <= k <= len(combined):
            out.append(combined[k - 1])
        else:
            out.append(None)
    return out


def gen_small(rng):
    cases = [
        ([], [], [], [1]),
        ([5], [], [], [1, 2]),
        ([], [7], [], [1, 2]),
        ([1, 2, 2, 3], [2, 4], [["A", 2]], [1, 2, 3, 4, 5]),
        ([1, 1, 1], [1, 1], [["A", 1], ["B", 1], ["A", 1]], [1, 2, 3]),
        ([10, 20, 30], [5, 15, 25, 35], [["A", 20], ["B", 15]], [1, 2, 3, 4, 5, 6, 7]),
        ([-5, 0, 5], [-10, 10], [["A", -5], ["B", 10]], [1, 2, 3]),
        ([1, 2, 3, 4], [1, 2, 3, 4], [["A", 1], ["B", 1], ["A", 2], ["B", 2], ["A", 3], ["B", 3], ["A", 4], ["B", 4]], [1, 2, 3]),
        ([100], [200], [["A", 100], ["B", 200]], [1]),
        ([1, 2, 3], [4, 5, 6], [["A", 9], ["B", 9]], [1, 2, 3, 4, 5, 6, 7]),
        ([3, 3, 3], [3, 3], [["A", 3], ["B", 3], ["A", 3], ["B", 3], ["A", 3]], [1, 2, 3, 4]),
        ([-100, -50, 0, 50, 100], [-75, -25, 25, 75], [["A", 0], ["B", -25]], [1, 2, 3, 4, 5, 6, 7, 8]),
        ([7], [7], [["A", 7], ["B", 7]], [1, 2]),
        ([2, 4, 6, 8], [1, 3, 5, 7], [["A", 4], ["B", 3], ["A", 8]], [1, 2, 3, 4, 5, 6, 7]),
        ([9, 9, 9, 9], [9, 9], [["A", 9], ["B", 9]], [1, 2, 3, 4, 5, 6, 7]),
        ([1], [1], [["A", 1]], [1, 2]),
        ([1, 2], [3, 4], [["A", 2], ["B", 4]], [1, 2, 3, 4]),
        ([5, 5, 5], [5, 5], [["A", 5], ["A", 5], ["A", 5], ["B", 5], ["B", 5]], [1]),
        ([0, 0, 0, 0], [0, 0], [["A", 0], ["B", 0]], [1, 2, 3, 4, 5, 6]),
        ([42], [], [], [1, 2, 3]),
    ]

    for _ in range(20):
        n = rng.randint(0, 5)
        m = rng.randint(0, 5)
        a = sorted(rng.randint(-3, 5) for _ in range(n))
        b = sorted(rng.randint(-3, 5) for _ in range(m))
        deletes = []
        for _ in range(rng.randint(0, 4)):
            side = rng.choice(["A", "B"])
            pool = a if side == "A" else b
            value = rng.choice(pool) if pool and rng.random() < 0.8 else rng.randint(-3, 5)
            deletes.append([side, value])
        queries = [rng.randint(1, 8) for _ in range(rng.randint(0, 6))]
        cases.append((a, b, deletes, queries))

    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        a = sorted(rng.randint(1, 100000, 20000))
        b = sorted(rng.randint(1, 100000, 20000))
        deletes = []
        for _ in range(40000):
            side = rng.choice(["A", "B"])
            pool = a if side == "A" else b
            value = rng.choice(pool) if rng.random() < 0.9 else rng.randint(1, 100000)
            deletes.append([side, value])
        queries = [rng.randint(1, 40000) for _ in range(40000)]
        cases.append((a, b, deletes, queries))
    return cases
