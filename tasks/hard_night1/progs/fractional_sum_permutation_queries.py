SPEC = """
fractional_sum_permutation_queries: Given an array a of distinct integers and a list of rotation queries, return one integer per query.

Function signature:
    fractional_sum_permutation_queries(a, queries)

Rules:
- a is a list of n distinct integers. n may be 0.
- queries is a list of integers. It may be empty.
- For each query i, let r be the nonnegative residue of i modulo n, using Python-style modulo: r = i % n. If n == 0, the answer for that query is 0.
- For n > 0, the answer for query i is:
      (sum_{j = 0}^{r - 1} a[(j + r) % n]) % (n + 1)
  where the sum is over j from 0 through r - 1 inclusive.
- Return a list of integers, one per query, in the same order as queries.
- a may contain negative integers. The returned value is always nonnegative because it is taken modulo n + 1.
- If n == 0, return a list of length len(queries) filled with 0. If queries is empty, return [].

Input size limits:
- 0 <= n <= 200000.
- 0 <= len(queries) <= 200000.
- Each a[i] is an integer with absolute value at most 1000000000.
- Each query i has absolute value at most 1000000000000000000.
- The solution must handle the largest sizes in about a second.

Worked example:
    a = [1, 2, 4, 8]
    queries = [0, 1, 2, 3, -1]
    fractional_sum_permutation_queries(a, queries) == [0, 2, 2, 1, 1]
"""

ENTRY = "fractional_sum_permutation_queries"


def brute(a, queries):
    n = len(a)
    if n == 0:
        return [0 for _ in queries]
    mod = n + 1
    out = []
    for i in queries:
        r = i % n
        total = 0
        for j in range(r):
            total += a[(j + r) % n]
        out.append(total % mod)
    return out


def gen_small(rng):
    cases = [
        ([], []),
        ([], [1, 2, -3]),
        ([5], []),
        ([5], [0]),
        ([5], [1]),
        ([5], [-1]),
        ([5], [10 ** 9]),
        ([-7], [2]),
        ([1, 2], [0, 1, 2, -1, 10]),
        ([1, 2], [5, 5, -5]),
        ([1, 2, 3], [0, 1, 2, 3, -1, -2, 4]),
        ([10, 20, 30, 40], [1, 2, -1]),
        ([1, 2, 4, 8], [0, 1, 2, 3, -1]),
        ([-100, 200, -300, 400], [0, 1, 2, 3, -1, -2, -3, 7]),
        ([10 ** 9, -10 ** 9, 0, 1], [0, 1, 2, 3, -1, -2, -3, 1000000]),
        ([1, 2, 3, 4, 5], [0, 1, 2, 3, 4, 5, -1, -2, -3, -4, -5, 6]),
        ([100, -1, 50, -50, 25], [1, 2, 3, 4, -1, -2, -3, -4]),
    ]
    for _ in range(12):
        n = rng.randint(1, 6)
        a = rng.sample(range(-20, 21), n)
        q = rng.randint(0, 6)
        queries = [rng.randint(-8, 8) for _ in range(q)]
        cases.append((a, queries))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        a = rng.sample(range(1000000), n)
        queries = [rng.randint(-10 ** 18, 10 ** 18) for _ in range(200000)]
        cases.append((a, queries))
    return cases
