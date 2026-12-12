SPEC = '''
kth_weighted_interval_stabbing_batch(intervals, queries)

You are given weighted intervals and offline queries.

Definitions:
- Each interval is a tuple (l, r, w), meaning integer points x with l <= x <= r are stabbed by this interval, and the interval contributes weight w to the stab weight at x.
- For an integer point x, stab_weight(x) = sum of w over all intervals (l, r, w) such that l <= x <= r.
- For a threshold B (integer, 0 <= B <= 3000), consider the integer points x = 0, 1, ..., B.
- For a query (k, B), let values be stab_weight(x) for x = 0, ..., B. Return the kth smallest value of values, using 1-based indexing.
- If k < 1 or k > B + 1, return -1 for that query.
- If queries is empty, return [].

Return value:
- A list of integers, one answer per query, in the same order as queries.

Input size limits:
- 0 <= len(intervals) <= 3000.
- 0 <= l <= r <= 3000.
- 1 <= w <= 100.
- 0 <= len(queries) <= 1000.
- Each query is (k, B) with 0 <= B <= 3000 and k an integer.
- The solution must handle the largest sizes in about one second.

Worked example:
intervals = [(1, 3, 2), (2, 4, 3)]
queries = [(1, 4), (2, 4), (5, 4), (6, 4)]
stab_weight(0)=0, stab_weight(1)=2, stab_weight(2)=5, stab_weight(3)=5, stab_weight(4)=3.
Sorted values for B=4: [0, 2, 3, 5, 5].
Return: [0, 2, 5, -1].
'''

ENTRY = "kth_weighted_interval_stabbing_batch"

def brute(intervals, queries):
    answers = []
    for k, B in queries:
        if k < 1 or k > B + 1:
            answers.append(-1)
            continue
        values = []
        for x in range(B + 1):
            total = 0
            for l, r, w in intervals:
                if l <= x <= r:
                    total += w
            values.append(total)
        values.sort()
        answers.append(values[k - 1])
    return answers

def gen_small(rng):
    cases = []
    cases.append(([], []))
    cases.append(([], [(1, 0)]))
    cases.append(([(2, 5, 3)], [(1, 0)]))
    cases.append(([(0, 10, 5)], [(1, 10)]))
    cases.append(([(1, 3, 2), (2, 4, 3)], [(1, 4), (2, 4), (5, 4), (6, 4)]))
    cases.append(([(0, 0, 7)], [(1, 0)]))
    cases.append(([(0, 2, 1), (1, 1, 100)], [(1, 2), (2, 2), (3, 2)]))
    cases.append(([(5, 9, 10)], [(1, 4)]))
    cases.append(([(0, 3, 1), (0, 3, 2)], [(1, 3), (2, 3), (3, 3), (4, 3)]))
    cases.append(([(0, 1, 1), (1, 2, 1), (2, 3, 1)], [(1, 3), (2, 3), (3, 3), (4, 3)]))
    cases.append(([(0, 2, 5), (1, 1, 1)], [(1, 2), (2, 2), (3, 2)]))
    cases.append(([(0, 0, 1), (0, 0, 2), (0, 0, 3)], [(1, 0), (2, 0), (3, 0), (4, 0)]))
    cases.append(([(0, 4, 1), (2, 4, 1)], [(1, 4), (2, 4), (3, 4), (4, 4), (5, 4), (6, 4)]))
    cases.append(([(0, 2, 10), (0, 2, 20)], [(1, 2), (2, 2), (3, 2)]))
    cases.append(([(0, 1, 1), (0, 1, 1), (0, 1, 1)], [(1, 1), (2, 1), (3, 1), (4, 1)]))
    cases.append(([(0, 3, 1), (1, 2, 1), (2, 3, 1)], [(1, 3), (2, 3), (3, 3), (4, 3)]))
    cases.append(([(0, 5, 1)], [(1, 5), (6, 5), (7, 5)]))
    cases.append(([(0, 0, 1)], [(1, 0), (2, 0)]))
    cases.append(([(0, 2, 1)], [(1, 2), (2, 2), (3, 2), (4, 2)]))
    cases.append(([(0, 1, 1), (1, 1, 1), (2, 2, 1)], [(1, 2), (2, 2), (3, 2), (4, 2)]))
    cases.append(([(0, 2, 1), (0, 2, 1)], [(1, 2), (2, 2), (3, 2)]))
    cases.append(([(0, 1, 1), (2, 3, 1)], [(1, 3), (2, 3), (3, 3), (4, 3)]))
    cases.append(([(0, 3, 1), (0, 3, 1), (0, 3, 1)], [(1, 3), (2, 3), (3, 3), (4, 3)]))
    cases.append(([(0, 2, 1), (1, 2, 1), (2, 2, 1)], [(1, 2), (2, 2), (3, 2)]))
    for _ in range(10):
        n = rng.randint(0, 3)
        B = rng.randint(0, 4)
        m = rng.randint(0, 4)
        intervals = []
        for _ in range(n):
            l = rng.randint(0, B)
            r = rng.randint(l, B)
            w = rng.randint(1, 20)
            intervals.append((l, r, w))
        queries = []
        for _ in range(m):
            Bq = rng.randint(0, B)
            k = rng.randint(1, Bq + 2)
            queries.append((k, Bq))
        cases.append((intervals, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 3000
        Bmax = 3000
        m = 1000
        intervals = []
        for _ in range(n):
            l = rng.randint(0, Bmax)
            r = rng.randint(l, Bmax)
            w = rng.randint(1, 100)
            intervals.append((l, r, w))
        queries = []
        for _ in range(m):
            B = rng.randint(0, Bmax)
            k = rng.randint(1, B + 2)
            queries.append((k, B))
        cases.append((intervals, queries))
    return cases
