SPEC = '''
sum_of_staircase_minima(a, ops)

You are given an integer list a of length n and a list ops of operations.
Each operation is one of:
  ("inc", i, delta): add delta to a[i]
  ("query", l, r):  ask for the minimum selected value in a[l..r]

For index i in [0, n-1], define left = a[i-1] if i > 0 else +infinity and
right = a[i+1] if i < n-1 else +infinity. Index i is staircase-selected iff
a[i] <= left and a[i] <= right. Inequalities are non-strict, so tied indices
are all selected.

For a query ("query", l, r), return the minimum a[i] over staircase-selected
indices i with l <= i <= r, or -1 if there is no selected index in that range.
For an "inc" operation, update a and do not append to the answer.

Return a list of integers: one result for every query operation, in the order
the queries appear in ops.

Input limits:
  0 <= n <= 120000
  0 <= len(ops) <= 120000
  a[i] and delta are integers with absolute value at most 10^9
  query ranges satisfy 0 <= l <= r < n when n > 0
The solution must handle the largest sizes in about a second.

Worked example:
  a = [4, 1, 5, 2, 3]
  ops = [("inc", 1, 1), ("query", 0, 4), ("query", 1, 3)]
  After the increment, a = [4, 2, 5, 2, 3].
  Selected indices are 1 and 3, both with value 2.
  The two queries return 2 and 2.
  Return [2, 2].
'''

ENTRY = "sum_of_staircase_minima"

def brute(a, ops):
    a = list(a)
    n = len(a)
    inf = float('inf')
    out = []
    for op in ops:
        if op[0] == "inc":
            i = op[1]
            delta = op[2]
            a[i] += delta
        elif op[0] == "query":
            l = op[1]
            r = op[2]
            best = None
            for i in range(l, r + 1):
                left = a[i - 1] if i > 0 else inf
                right = a[i + 1] if i < n - 1 else inf
                if a[i] <= left and a[i] <= right:
                    if best is None or a[i] < best:
                        best = a[i]
            out.append(-1 if best is None else best)
        else:
            raise ValueError("unknown operation")
    return out

def gen_small(rng):
    return [
        ([], []),
        ([5], [("query", 0, 0)]),
        ([5], [("inc", 0, 3), ("query", 0, 0)]),
        ([1, 2], [("query", 0, 1)]),
        ([2, 1], [("query", 0, 1)]),
        ([3, 3], [("query", 0, 1)]),
        ([2, 2, 2], [("query", 0, 2)]),
        ([5, 1, 4, 1, 3], [("query", 0, 4)]),
        ([1, 2, 3], [("query", 0, 2)]),
        ([3, 2, 1], [("query", 0, 2)]),
        ([2, 1, 2], [("query", 0, 2)]),
        ([2, 1, 2], [("inc", 1, 5), ("query", 0, 2)]),
        ([5, 1], [("inc", 0, -10), ("query", 0, 1)]),
        ([10 ** 9, -10 ** 9, 10 ** 9], [("query", 0, 2)]),
        ([-10 ** 9, 10 ** 9], [("query", 0, 1)]),
        ([9, 1, 8, 2, 7], [("query", 1, 3)]),
        ([4, 1, 4, 2, 4], [("query", 0, 4), ("query", 2, 4)]),
        ([3, 3, 3], [("inc", 1, -1), ("query", 0, 2)]),
        ([1, 2, 1], [("inc", 1, -1), ("query", 0, 2)]),
        ([1, 2, 3, 4], [("inc", 0, -5), ("query", 0, 3)]),
        ([4, 3, 2, 1], [("inc", 3, -5), ("query", 0, 3)]),
        ([5, 4, 3, 4, 5], [("inc", 2, -10), ("query", 0, 4)]),
        ([0, 5, 5, 0], [("query", 1, 2)]),
        ([7], [("inc", 0, 2)]),
        ([8, 1, 9], []),
        ([1, 2, 3, 4, 5], [("query", 2, 4)]),
        ([5, 4, 3, 2, 1], [("query", 0, 4)]),
        ([2, 1, 2, 1, 2], [("query", 0, 4)]),
        ([1, 2, 1, 2, 1], [("query", 0, 4)]),
        ([10, 9, 8, 7, 6, 5, 4, 3, 2, 1], [("query", 0, 9)]),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [("query", 0, 9)]),
    ]

def gen_large(rng):
    cases = []

    n = 120000
    a = [rng.randint(-1000000, 1000000) for _ in range(n)]
    ops = []
    for _ in range(120000):
        if rng.random() < 0.5:
            ops.append(("inc", rng.randrange(n), rng.randint(-1000, 1000)))
        else:
            l = rng.randrange(n)
            r = rng.randrange(l, n)
            ops.append(("query", l, r))
    cases.append((a, ops))

    n = 120000
    a = [7] * n
    ops = []
    for _ in range(120000):
        if rng.random() < 0.4:
            ops.append(("inc", rng.randrange(n), rng.randint(-5, 5)))
        else:
            l = rng.randrange(n)
            r = rng.randrange(l, n)
            ops.append(("query", l, r))
    cases.append((a, ops))

    n = 120000
    a = list(range(n, 0, -1))
    ops = []
    for _ in range(120000):
        if rng.random() < 0.5:
            ops.append(("inc", rng.randrange(n), rng.randint(-100, 100)))
        else:
            l = rng.randrange(n)
            r = rng.randrange(l, n)
            ops.append(("query", l, r))
    cases.append((a, ops))

    return cases
