SPEC = '''
online_set_union_queries_offline(a, queries, U)

You are given a fixed universe of integer elements 1..U and an array a of length n whose values are all in [1, U]. For each query [l, r], where 0 <= l <= r < n, compute the number of distinct elements in the subarray a[l:r+1]. Equivalently, take the union of the singleton sets {a[l]}, {a[l+1]}, ..., {a[r]} and return the size of that union.

Return a list of integers, one per query, in the same order as the input queries.

Rules:
- a is a list of n integers.
- queries is a list of q pairs [l, r], inclusive and 0-based.
- U is a positive integer; every value in a is between 1 and U inclusive.
- 0 <= n <= 120000, 0 <= q <= 120000, 1 <= U <= 120000.
- The largest cases have n = q = U = 120000. A correct solution must handle all three largest cases in about a second.
- Return only the list of query answers.

Worked example:
a = [3, 1, 3, 2]
queries = [[0, 3], [0, 1], [2, 2]]
U = 5
returns [3, 2, 1]
because a[0:4] has distinct values {3, 1, 2}, a[0:2] has distinct values {3, 1}, and a[2:3] has distinct values {3}.
'''

ENTRY = "online_set_union_queries_offline"

def brute(a, queries, U):
    answers = []
    for query in queries:
        l, r = query
        answers.append(len(set(a[l:r + 1])))
    return answers

def gen_small(rng):
    cases = [
        ([], [], 1),
        ([5], [[0, 0]], 5),
        ([5], [[0, 0]], 10),
        ([1, 1, 1], [[0, 2]], 3),
        ([1, 2, 3], [[0, 2]], 3),
        ([2, 2, 1, 2], [[0, 3], [0, 1], [2, 2], [1, 3]], 4),
        ([7], [[0, 0], [0, 0]], 7),
        ([1, 2, 1, 2, 1], [[0, 4], [0, 1], [1, 2], [2, 4]], 2),
        ([9, 8, 7, 6, 5], [[0, 4], [1, 3], [2, 2]], 9),
        ([4, 4, 4, 4], [[0, 3], [1, 2]], 4),
        ([1], [[0, 0]], 100),
        ([3, 1, 2, 3, 1], [[0, 4], [0, 2], [2, 4], [1, 3]], 3),
        ([2, 1, 2, 1], [[0, 3], [0, 0], [1, 2], [2, 3]], 2),
        ([5, 5, 5, 5, 5], [[0, 4], [0, 1], [2, 4]], 5),
        ([1, 2, 3, 4, 5], [[0, 4], [0, 0], [4, 4], [1, 3]], 5),
        ([6, 6, 1, 1, 6], [[0, 4], [0, 1], [2, 3], [3, 4]], 6),
        ([2, 2, 2, 1, 1, 1], [[0, 5], [0, 2], [3, 5], [0, 5]], 2),
        ([1, 1, 2, 2, 3, 3], [[0, 5], [0, 1], [2, 3], [4, 5]], 3),
    ]
    for _ in range(12):
        n = rng.randint(0, 6)
        U = rng.randint(1, 6)
        a = [rng.randint(1, U) for _ in range(n)]
        q = 0 if n == 0 else rng.randint(0, 5)
        queries = []
        for _ in range(q):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            queries.append([l, r])
        cases.append((a, queries, U))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 120000
        U = 120000
        q = 120000
        a = [rng.randint(1, U) for _ in range(n)]
        queries = []
        for _ in range(q):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            queries.append([l, r])
        cases.append((a, queries, U))
    return cases
