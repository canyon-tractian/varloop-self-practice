SPEC = '''
offline_dynamic_interval_rank_query(intervals, operations)

intervals is a list of n tuples (start, end, weight).
operations is a list of m tuples (op, interval_index, bucket), processed in order.
op is either 'insert' or 'delete'.
Initially every interval is assigned to bucket 0.
For 'insert', interval_index is moved to bucket (if it was assigned elsewhere, it leaves that bucket).
For 'delete', interval_index is removed from bucket only if it is currently assigned to that bucket; otherwise the operation is a no-op.
After all operations are processed, consider only assigned intervals.
Within each nonempty bucket, rank intervals by weight descending; rank 1 is the largest weight.
Ties in weight are broken by smaller interval_index first.
Return a list of tuples (interval_index, bucket, rank) for all assigned intervals, sorted by interval_index ascending.
Unassigned intervals are omitted.

Input limits: 0 <= n <= 20000, 0 <= m <= 60000, buckets are integers 0..99, weights are integers with absolute value at most 10^9, start/end are integers.
The solution must handle the largest inputs in about one second.

Worked example:
intervals = [(0, 10, 5), (1, 2, 5), (3, 4, 9)]
operations = [('insert', 0, 7), ('insert', 1, 7), ('insert', 2, 7)]
return [(0, 7, 2), (1, 7, 3), (2, 7, 1)]
'''

ENTRY = "offline_dynamic_interval_rank_query"


def brute(intervals, operations):
    n = len(intervals)
    bucket = [0] * n
    assigned = [True] * n

    for op, idx, b in operations:
        if op == 'insert':
            bucket[idx] = b
            assigned[idx] = True
        elif op == 'delete':
            if assigned[idx] and bucket[idx] == b:
                assigned[idx] = False
        else:
            raise ValueError("unknown op")

    groups = {}
    for i in range(n):
        if assigned[i]:
            groups.setdefault(bucket[i], []).append(i)

    out = []
    for b, idxs in groups.items():
        ordered = sorted(idxs, key=lambda i: (-intervals[i][2], i))
        for rank, i in enumerate(ordered, start=1):
            out.append((i, b, rank))
    out.sort(key=lambda x: x[0])
    return out


def gen_small(rng):
    cases = []
    cases.append(([], []))
    cases.append(([(0, 10, 5)], []))
    cases.append(([(0, 10, 5), (1, 2, 5), (3, 4, 9)], []))
    cases.append(([(0, 1, -100), (0, 1, 100), (0, 1, 0)], []))
    cases.append(([(0, 1, 1), (0, 1, 2)], [('insert', 0, 5), ('insert', 1, 5)]))
    cases.append(([(0, 1, 1), (0, 1, 2)], [('delete', 0, 0)]))
    cases.append(([(0, 1, 1), (0, 1, 2)], [('delete', 0, 9)]))
    cases.append(([(0, 1, 1), (0, 1, 2)], [('insert', 0, 3), ('insert', 0, 4)]))
    cases.append(([(0, 1, 1), (0, 1, 2)], [('insert', 0, 3), ('delete', 0, 3)]))
    cases.append(([(0, 1, 7)], [('insert', 0, 0), ('delete', 0, 0)]))
    cases.append(([(0, 1, 1), (0, 1, 1), (0, 1, 1)], [('insert', 0, 2), ('insert', 1, 2), ('insert', 2, 2)]))
    cases.append(([(0, 1, 1), (0, 1, 2), (0, 1, 3)], [('insert', 0, 1), ('insert', 1, 1), ('insert', 2, 2)]))
    cases.append(([(0, 1, 5), (0, 1, 5)], [('insert', 0, 9), ('insert', 1, 9), ('delete', 0, 9)]))
    cases.append(([(0, 1, -5), (0, 1, -5), (0, 1, 10)], [('insert', 0, 1), ('insert', 1, 1), ('insert', 2, 1)]))
    cases.append(([(0, 1, 1), (0, 1, 2), (0, 1, 3), (0, 1, 4)], [('insert', 0, 1), ('insert', 1, 1), ('insert', 2, 2), ('insert', 3, 2)]))
    cases.append(([(0, 1, 1), (0, 1, 2), (0, 1, 3)], [('insert', 0, 1), ('insert', 1, 1), ('insert', 2, 1), ('delete', 1, 1)]))
    cases.append(([(0, 1, 1), (0, 1, 2), (0, 1, 3)], [('insert', 0, 1), ('insert', 1, 1), ('insert', 2, 1), ('delete', 0, 2)]))
    cases.append(([(0, 1, 1), (0, 1, 2)], [('insert', 0, 1), ('insert', 1, 1), ('insert', 0, 2)]))
    cases.append(([(0, 1, 1), (0, 1, 2)], [('insert', 0, 1), ('insert', 1, 1), ('delete', 0, 1), ('insert', 0, 1)]))
    cases.append(([(0, 1, 1), (0, 1, 2), (0, 1, 3), (0, 1, 4), (0, 1, 5)], [('insert', i, i % 2) for i in range(5)]))

    for _ in range(10):
        n = rng.randint(0, 6)
        intervals = []
        for _ in range(n):
            s = rng.randint(-10, 10)
            intervals.append((s, s + rng.randint(0, 10), rng.randint(-20, 20)))
        m = rng.randint(0, 12)
        ops = []
        for _ in range(m):
            if n == 0:
                break
            op = rng.choice(['insert', 'delete'])
            idx = rng.randrange(n)
            b = rng.randint(0, 3)
            ops.append((op, idx, b))
        cases.append((intervals, ops))

    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 20000
        intervals = []
        for _ in range(n):
            s = rng.randint(-10 ** 6, 10 ** 6)
            intervals.append((s, s + rng.randint(0, 10 ** 6), rng.randint(-10 ** 9, 10 ** 9)))
        m = 60000
        ops = []
        for _ in range(m):
            op = rng.choice(['insert', 'delete'])
            idx = rng.randrange(n)
            b = rng.randint(0, 99)
            ops.append((op, idx, b))
        cases.append((intervals, ops))
    return cases
