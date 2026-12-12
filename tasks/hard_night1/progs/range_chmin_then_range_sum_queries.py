SPEC = '''
range_chmin_then_range_sum_queries(a, queries)

You are given an integer array a of length n, where 0 <= n <= 200000, and a list queries of length m, where 0 <= m <= 200000. Each query is either:

  ["chmin", l, r, x]
  ["sum", l, r]

Indices l and r are 0-based inclusive indices with 0 <= l <= r < n. All array values and x are integers with 0 <= value <= 1000000000.

Process the queries in order. For a "chmin" query, for every index i with l <= i <= r, replace a[i] by min(a[i], x). For a "sum" query, append the sum of a[l] through a[r], inclusive, to the output list. Return the list of integers produced by the "sum" queries, in the order they were queried.

Input size limits: n and m are at most 200000, and the total number of operations is at most 200000. The solution must handle the largest sizes in about one second.

Worked example:
a = [5, 1, 4, 2]
queries = [
  ["chmin", 0, 2, 3],
  ["sum", 0, 3],
  ["chmin", 1, 3, 1],
  ["sum", 0, 3]
]

After the first "chmin", a becomes [3, 1, 3, 2], so the first sum is 3 + 1 + 3 + 2 = 9.
After the second "chmin", a becomes [3, 1, 1, 1], so the second sum is 3 + 1 + 1 + 1 = 6.
Return [9, 6].
'''

ENTRY = "range_chmin_then_range_sum_queries"

def brute(a, queries):
    arr = list(a)
    out = []
    for q in queries:
        op = q[0]
        if op == "chmin":
            _, l, r, x = q
            for i in range(l, r + 1):
                if arr[i] > x:
                    arr[i] = x
        elif op == "sum":
            _, l, r = q
            out.append(sum(arr[l:r + 1]))
        else:
            raise ValueError("unknown query")
    return out

def gen_small(rng):
    cases = [
        ([], []),
        ([7], []),
        ([5], [["sum", 0, 0]]),
        ([5], [["chmin", 0, 0, 10], ["sum", 0, 0]]),
        ([5], [["chmin", 0, 0, 3], ["sum", 0, 0]]),
        ([3, 3, 3], [["chmin", 0, 2, 9], ["sum", 0, 2]]),
        ([3, 3, 3], [["chmin", 0, 2, 2], ["sum", 0, 2]]),
        ([9, 1, 9, 1], [["chmin", 0, 3, 5], ["sum", 0, 3]]),
        ([0, 0, 0], [["chmin", 0, 2, 0], ["sum", 0, 2]]),
        ([1000000000, 1000000000], [["chmin", 0, 1, 1000000000], ["sum", 0, 1]]),
        ([1000000000, 0], [["chmin", 0, 1, 0], ["sum", 0, 1]]),
        ([4, 2, 8, 6], [["chmin", 1, 2, 3], ["sum", 0, 3], ["chmin", 0, 3, 2], ["sum", 0, 3]]),
        ([1, 2, 3, 4, 5], [["sum", 1, 3]]),
        ([1, 2, 3, 4, 5], [["chmin", 0, 4, 2], ["sum", 0, 4]]),
        ([5, 5, 5, 5], [["chmin", 0, 3, 4], ["chmin", 0, 3, 6], ["sum", 0, 3]]),
        ([2, 8, 2, 8], [["chmin", 0, 3, 5], ["sum", 0, 3]]),
        ([100, 200, 300], [["chmin", 0, 1, 250], ["sum", 0, 2]]),
        ([100, 200, 300], [["chmin", 0, 2, 150], ["sum", 0, 2]]),
        ([7, 7, 7], [["chmin", 0, 2, 7], ["sum", 0, 2]]),
        ([1, 2, 3], [["sum", 0, 0], ["sum", 1, 1], ["sum", 2, 2]]),
    ]
    for _ in range(15):
        n = rng.randint(0, 6)
        a = [rng.randint(0, 20) for _ in range(n)]
        queries = []
        if n > 0:
            for _ in range(rng.randint(0, 8)):
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                if rng.random() < 0.5:
                    queries.append(["chmin", l, r, rng.randint(0, 20)])
                else:
                    queries.append(["sum", l, r])
        cases.append((a, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        a = [rng.randint(0, 1000000000) for _ in range(n)]
        queries = []
        for i in range(200000):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            if i % 2 == 0:
                queries.append(["chmin", l, r, rng.randint(0, 1000000000)])
            else:
                queries.append(["sum", l, r])
        cases.append((a, queries))
    return cases
