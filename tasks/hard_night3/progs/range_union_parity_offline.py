SPEC = """range_union_parity_offline(n, queries)

Universe: integers 0 through n - 1 inclusive.
Each query is a list of intervals. Each interval is [left, right], inclusive, with 0 <= left <= right < n.
The union of a query is the set of integers covered by at least one of its intervals.
Return a list of booleans, one per query: True iff the union size is odd, otherwise False.

Limits: n <= 200000, number of queries <= 5000, total number of intervals across all queries <= 60000.
The solution must handle the largest sizes in about a second.

Worked example:
range_union_parity_offline(10, [[[1, 3], [2, 5]], [[0, 0], [4, 4]]])
returns [True, False]
because the first union is [1, 5] with size 5, and the second union is {0, 4} with size 2.
"""

ENTRY = "range_union_parity_offline"

def brute(n, queries):
    answers = []
    for intervals in queries:
        covered = [False] * n
        for interval in intervals:
            left, right = interval
            for x in range(left, right + 1):
                covered[x] = True
        answers.append(sum(covered) % 2 == 1)
    return answers

def gen_small(rng):
    cases = [
        (0, []),
        (5, []),
        (3, [[]]),
        (1, [[[0, 0]]]),
        (5, [[[2, 2]]]),
        (5, [[[1, 3], [1, 3]]]),
        (5, [[[1, 2], [3, 4]]]),
        (5, [[[1, 4], [2, 3]]]),
        (5, [[[0, 4]]]),
        (5, [[[0, 0], [4, 4]]]),
        (6, [[[0, 1], [2, 3], [4, 5]]]),
        (6, [[[0, 2], [3, 5]]]),
        (6, [[[0, 2], [4, 5]]]),
        (7, [[[0, 6]]]),
        (7, [[[0, 0], [2, 2], [4, 4], [6, 6]]]),
        (7, [[[0, 1], [2, 3], [4, 5], [6, 6]]]),
        (8, [[[0, 7]]]),
        (8, [[[0, 3], [4, 7]]]),
        (8, [[[0, 3], [5, 7]]]),
        (8, [[[0, 2], [5, 7]]]),
        (9, [[[0, 8]]]),
        (9, [[[0, 0], [2, 2], [4, 4], [6, 6], [8, 8]]]),
        (9, [[[0, 1], [2, 3], [4, 5], [6, 7], [8, 8]]]),
        (10, [[[1, 2], [3, 4], [5, 6], [7, 8]]]),
        (10, [[[0, 0], [2, 2], [4, 4], [6, 6], [8, 8], [9, 9]]]),
        (10, [[[0, 1], [2, 3], [4, 5], [6, 7], [8, 9]]]),
        (4, [[[0, 3], [0, 3], [1, 2]]]),
        (4, [[[0, 1], [2, 3]]]),
        (4, [[[0, 2], [3, 3]]]),
        (4, [[[0, 1], [2, 2]]]),
    ]
    return cases

def gen_large(rng):
    cases = []
    n = 200000
    m = 5000
    total = 60000
    per_query = total // m
    for _ in range(3):
        queries = []
        for _ in range(m):
            intervals = []
            for _ in range(per_query):
                left = rng.randrange(n)
                right = rng.randrange(left, n)
                intervals.append([left, right])
            queries.append(intervals)
        cases.append((n, queries))
    return cases
