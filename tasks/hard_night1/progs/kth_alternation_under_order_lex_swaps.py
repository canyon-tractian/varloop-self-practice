SPEC = '''
kth_alternation_under_order_lex_swaps(n, k, B, must_precede)

Start from the ordering [1, 2, ..., n]. You may perform at most B adjacent swaps, where an adjacent swap exchanges the values in two neighboring positions. A final ordering is feasible when every pair [i, j] in must_precede is satisfied, meaning value i appears before value j in the final ordering.

Return a two-element list [ordering, rank]:
- If k == 0, return [None, count], where count is the number of feasible final orderings.
- If k < 1 or k > count, return [None, 0].
- Otherwise return [the kth feasible ordering in lexicographic order, k].

Lexicographic order compares the returned lists element by element.

Input limits: 1 <= n <= 2000, 0 <= B <= 2, 0 <= len(must_precede) <= 64, and k is an integer. The largest cases must be solvable in about a second.

Worked example:
kth_alternation_under_order_lex_swaps(3, 2, 1, [])
returns [[1, 3, 2], 2]
because the feasible orderings in lexicographic order are [[1, 2, 3], [1, 3, 2], [2, 1, 3]].
'''

ENTRY = "kth_alternation_under_order_lex_swaps"

def brute(n, k, B, must_precede):
    start = tuple(range(1, n + 1))
    reachable = {start}
    frontier = [start]
    for _ in range(B):
        new_frontier = []
        for perm in frontier:
            for i in range(n - 1):
                lst = list(perm)
                lst[i], lst[i + 1] = lst[i + 1], lst[i]
                q = tuple(lst)
                if q not in reachable:
                    reachable.add(q)
                    new_frontier.append(q)
        frontier = new_frontier
        if not frontier:
            break

    feasible = []
    for perm in reachable:
        pos = [0] * (n + 1)
        for idx, val in enumerate(perm, start=1):
            pos[val] = idx
        ok = True
        for pair in must_precede:
            i, j = pair[0], pair[1]
            if not (pos[i] < pos[j]):
                ok = False
                break
        if ok:
            feasible.append(list(perm))

    feasible.sort()
    count = len(feasible)
    if k == 0:
        return [None, count]
    if k < 1 or k > count:
        return [None, 0]
    return [feasible[k - 1], k]

def gen_small(rng):
    cases = [
        (1, 1, 0, []),
        (1, 0, 0, []),
        (1, 2, 0, []),
        (2, 1, 0, []),
        (2, 2, 0, []),
        (2, 1, 1, []),
        (2, 2, 1, []),
        (2, 3, 1, []),
        (3, 1, 1, []),
        (3, 2, 1, []),
        (3, 3, 1, []),
        (3, 4, 1, []),
        (3, 1, 2, []),
        (3, 2, 2, []),
        (3, 1, 2, [[1, 2]]),
        (3, 1, 2, [[2, 1]]),
        (3, 1, 2, [[1, 3], [2, 3]]),
        (3, 1, 2, [[2, 1], [1, 2]]),
        (4, 1, 2, [[1, 4], [2, 3]]),
        (4, 1, 2, [[2, 1], [1, 2]]),
        (4, 0, 2, [[1, 4]]),
        (4, 1, 1, [[1, 4]]),
        (4, 2, 1, [[1, 4]]),
        (5, 1, 2, []),
        (5, 2, 2, []),
        (5, 0, 2, []),
        (5, 100, 2, []),
        (6, 1, 2, []),
        (6, 0, 2, []),
        (6, 2, 2, [[1, 6]]),
    ]
    for _ in range(8):
        n = rng.randint(1, 5)
        B = rng.randint(0, 2)
        m = rng.randint(0, 3)
        cons = []
        for _ in range(m):
            i = rng.randint(1, n)
            j = rng.randint(1, n)
            if i != j:
                cons.append([i, j])
        k = rng.randint(-1, 8)
        cases.append((n, k, B, cons))
    return cases

def gen_large(rng):
    return [
        (2000, 1, 2, []),
        (2000, 2, 2, [[1, 2]]),
        (1500, 0, 1, [[1, 1500]]),
    ]
