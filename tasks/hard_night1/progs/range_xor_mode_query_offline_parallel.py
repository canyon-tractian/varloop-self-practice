SPEC = '''
range_xor_mode_query_offline_parallel(n, ref, queries)

You are given n bit positions and a reference initialization ref of length n. Each query is a tuple (l, r, mode, answer), where 0 <= l <= r < n, mode is 0 or 1, and answer is 0 or 1.

For a candidate initialization x of length n, mode 0 requires that the XOR of x[l], x[l+1], ..., x[r] equals answer. Mode 1 requires that the OR of x[l], x[l+1], ..., x[r] equals answer.

Find x in {0, 1}^n that satisfies every query and minimizes the cost, defined as the number of indices i in [0, n) for which x[i] != ref[i]. Among all minimum-cost solutions, return the lexicographically smallest x, comparing x[0] first, then x[1], and so on.

Return a tuple (cost, x). If no candidate satisfies all queries, return (-1, []). If n == 0, return (0, []).

Limits: 0 <= n <= 200000, 0 <= m <= 200000 where m is the number of queries, 0 <= l <= r < n, mode in {0, 1}, and answer in {0, 1}. The solution must handle the largest allowed sizes in about a second.

Worked example:
range_xor_mode_query_offline_parallel(4, [0, 0, 0, 0], [(0, 1, 0, 1), (2, 3, 0, 0)])
returns (1, [1, 0, 0, 0]).
'''

ENTRY = "range_xor_mode_query_offline_parallel"


def brute(n, ref, queries):
    if not isinstance(n, int) or n < 0:
        return (-1, [])
    if len(ref) != n:
        return (-1, [])
    for q in queries:
        if len(q) != 4:
            return (-1, [])
        l, r, mode, answer = q
        if not isinstance(l, int) or not isinstance(r, int) or not isinstance(mode, int) or not isinstance(answer, int):
            return (-1, [])
        if mode not in (0, 1) or answer not in (0, 1):
            return (-1, [])
        if n == 0:
            return (-1, [])
        if l < 0 or r >= n or l > r:
            return (-1, [])

    best_cost = None
    best_x = None
    for mask in range(1 << n):
        x = [(mask >> (n - 1 - i)) & 1 for i in range(n)]
        ok = True
        for l, r, mode, answer in queries:
            if mode == 0:
                value = 0
                for i in range(l, r + 1):
                    value ^= x[i]
            else:
                value = 0
                for i in range(l, r + 1):
                    value |= x[i]
            if value != answer:
                ok = False
                break
        if not ok:
            continue
        cost = sum(1 for i in range(n) if x[i] != ref[i])
        if best_cost is None or cost < best_cost or (cost == best_cost and x < best_x):
            best_cost = cost
            best_x = x
    if best_cost is None:
        return (-1, [])
    return (best_cost, best_x)


def gen_small(rng):
    cases = [
        (0, [], []),
        (1, [0], []),
        (1, [1], []),
        (1, [0], [(0, 0, 0, 1)]),
        (1, [0], [(0, 0, 1, 1)]),
        (2, [0, 0], [(0, 1, 0, 1)]),
        (2, [1, 1], [(0, 1, 0, 1)]),
        (2, [0, 0], [(0, 1, 1, 1)]),
        (2, [1, 1], [(0, 1, 1, 0)]),
        (3, [0, 0, 0], [(0, 2, 0, 1)]),
        (3, [0, 0, 0], [(0, 2, 0, 0)]),
        (3, [0, 0, 0], [(0, 1, 0, 1), (1, 2, 0, 1)]),
        (2, [0, 0], [(0, 0, 0, 0), (0, 0, 0, 1)]),
        (2, [0, 0], [(0, 1, 0, 1), (0, 1, 1, 0)]),
        (4, [1, 0, 1, 0], [(0, 3, 0, 0)]),
        (4, [0, 0, 0, 0], [(0, 3, 1, 1)]),
        (4, [1, 1, 1, 1], [(0, 3, 1, 0)]),
        (5, [0, 0, 0, 0, 0], [(0, 4, 0, 1)]),
        (5, [0, 0, 0, 0, 0], [(0, 4, 0, 0), (0, 2, 0, 1)]),
        (6, [0, 0, 0, 0, 0, 0], [(0, 5, 0, 1)]),
        (7, [0, 0, 0, 0, 0, 0, 0], [(0, 6, 0, 1)]),
        (7, [1, 1, 1, 1, 1, 1, 1], [(0, 6, 0, 0)]),
        (3, [0, 0, 0], [(0, 0, 0, 1), (1, 1, 0, 1)]),
        (3, [0, 0, 0], [(0, 2, 1, 1), (0, 2, 0, 0)]),
        (4, [0, 0, 0, 0], [(0, 3, 1, 1), (0, 3, 0, 1)]),
    ]
    for _ in range(30):
        n = rng.randint(0, 6)
        ref = [rng.randint(0, 1) for _ in range(n)]
        if n == 0:
            queries = []
        else:
            m = rng.randint(0, 4)
            queries = []
            for _ in range(m):
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                mode = rng.randint(0, 1)
                answer = rng.randint(0, 1)
                queries.append((l, r, mode, answer))
        cases.append((n, ref, queries))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        ref = [rng.randint(0, 1) for _ in range(n)]
        x = [rng.randint(0, 1) for _ in range(n)]
        queries = [(i, i, 0, x[i]) for i in range(n)]
        cases.append((n, ref, queries))
    return cases
