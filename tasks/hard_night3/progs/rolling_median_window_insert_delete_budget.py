SPEC = '''
rolling_median_window_insert_delete_budget(a, w, insert_budget, delete_budget, queries)

Maintain a sliding window over the list `a` and answer median queries after updates.

Input:
- `a`: list of n integers, 0 <= n <= 30000.
- `w`: positive integer window size, 1 <= w <= 1000.
- `insert_budget`: nonnegative integer, 0 <= insert_budget <= 500.
- `delete_budget`: nonnegative integer, 0 <= delete_budget <= 500.
- `queries`: list of m tuples, 0 <= m <= 30000. Each query is one of:
  - `("slide",)`: if there is a next element in `a`, remove the leftmost element of the current window if it is nonempty, append `a[pos]`, and advance `pos` by 1. If `pos >= len(a)`, do nothing.
  - `("insert", x)`: if `insert_budget > 0`, append `x` to the right end of the current window and decrement `insert_budget`. Otherwise do nothing.
  - `("delete", x)`: if `delete_budget > 0` and `x` occurs in the current window, remove the leftmost occurrence of `x` and decrement `delete_budget`. Otherwise do nothing.
  - `("median",)`: append the median of the current window to the output.

Initial state:
- The current window is `a[:w]` (all of `a` if `w > n`).
- `pos = min(w, n)`.

Median rule:
- Sort the current window. If its length is odd, return the middle element as a float. If its length is even, return the average of the two middle elements as a float.

Return value:
- A list of floats, one median for each `("median",)` query, in query order.

Limits:
- n, m <= 30000, w <= 1000, budgets <= 500.
- Values are integers in [-1000000, 1000000].
- A solution must handle the largest sizes in about a second.

Worked example:
`a = [1, 2, 3, 4, 5]`, `w = 2`, `insert_budget = 1`, `delete_budget = 1`,
`queries = [("median",), ("slide",), ("insert", 10), ("median",), ("delete", 2), ("median",)]`
returns `[1.5, 3.0, 6.5]`.
'''

ENTRY = "rolling_median_window_insert_delete_budget"


def brute(a, w, insert_budget, delete_budget, queries):
    n = len(a)
    window = list(a[:w])
    pos = min(w, n)
    ins = insert_budget
    dele = delete_budget
    out = []

    for q in queries:
        op = q[0]
        if op == "slide":
            if pos < n:
                if window:
                    window.pop(0)
                window.append(a[pos])
                pos += 1
        elif op == "insert":
            x = q[1]
            if ins > 0:
                window.append(x)
                ins -= 1
        elif op == "delete":
            x = q[1]
            if dele > 0 and x in window:
                window.remove(x)
                dele -= 1
        elif op == "median":
            s = sorted(window)
            if not s:
                out.append(0.0)
            else:
                mid = len(s) // 2
                if len(s) % 2 == 1:
                    out.append(float(s[mid]))
                else:
                    out.append((s[mid - 1] + s[mid]) / 2.0)
    return out


def gen_small(rng):
    cases = [
        ([], 1, 0, 0, [("median",)]),
        ([7], 1, 0, 0, [("median",)]),
        ([1, 2, 3, 4], 2, 0, 0, [("median",), ("slide",), ("median",)]),
        ([5, 5, 5], 3, 0, 0, [("median",)]),
        ([1, 2, 3, 4, 5, 6], 3, 0, 0, [("median",)]),
        ([10, 20, 30], 5, 1, 1, [("insert", 40), ("median",), ("delete", 10), ("median",)]),
        ([1, 2, 3], 1, 2, 2, [("insert", 9), ("insert", 8), ("median",)]),
        ([1, 2, 3], 2, 0, 0, [("insert", 9), ("median",)]),
        ([1, 2, 3], 2, 0, 0, [("delete", 9), ("median",)]),
        ([1, 2, 3], 2, 0, 1, [("delete", 2), ("median",)]),
        ([1, 2, 3, 4], 2, 1, 1, [("slide",), ("slide",), ("slide",), ("median",)]),
        ([3, 1, 2], 2, 1, 1, [("insert", 4), ("delete", 1), ("median",)]),
        ([-5, -1, 0, 5], 2, 1, 1, [("insert", -10), ("median",), ("delete", 5), ("median",)]),
        ([2, 2, 2, 2], 2, 1, 1, [("delete", 2), ("median",)]),
        ([1, 2, 3, 4, 5], 4, 1, 1, [("slide",), ("insert", 9), ("delete", 1), ("median",)]),
    ]
    while len(cases) < 25:
        n = rng.randint(0, 8)
        w = rng.randint(1, 4)
        ins = rng.randint(0, 2)
        dele = rng.randint(0, 2)
        m = rng.randint(1, 8)
        a = [rng.randint(-5, 5) for _ in range(n)]
        queries = []
        for _ in range(m):
            r = rng.random()
            if r < 0.25:
                queries.append(("slide",))
            elif r < 0.5:
                queries.append(("insert", rng.randint(-5, 5)))
            elif r < 0.75:
                queries.append(("delete", rng.randint(-5, 5)))
            else:
                queries.append(("median",))
        cases.append((a, w, ins, dele, queries))
    return cases[:25]


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 30000
        w = 1000
        ins = 400
        dele = 400
        m = 30000
        a = [rng.randint(-1000000, 1000000) for _ in range(n)]
        queries = []
        for _ in range(m):
            r = rng.random()
            if r < 0.30:
                queries.append(("slide",))
            elif r < 0.50:
                queries.append(("insert", rng.randint(-1000000, 1000000)))
            elif r < 0.70:
                queries.append(("delete", rng.randint(-1000000, 1000000)))
            else:
                queries.append(("median",))
        cases.append((a, w, ins, dele, queries))
    return cases
