SPEC = '''
slope_trick_prefix_cap_plan: Given convex lower bound functions, choose nondecreasing integer caps for each index while honoring alternating capacity budgets to minimize summed area.

Function signature:
    slope_trick_prefix_cap_plan(n, M, f, budget_even, budget_odd)

Input:
    n: number of indices, 0 <= n <= 2000.
    M: maximum cap value, 0 <= M <= 1000.
    f: list of n lists. f[i] has length M + 1 and gives the values of convex lower bound function i at integer points 0, 1, ..., M. For each i, the increments f[i][k + 1] - f[i][k] are nondecreasing as k increases.
    budget_even: nonnegative integer upper bound on the sum of caps at even indices 0, 2, 4, ... .
    budget_odd: nonnegative integer upper bound on the sum of caps at odd indices 1, 3, 5, ... .

Choose integer caps c_0, ..., c_{n-1} such that:
    0 <= c_i <= M for every i;
    c_0 <= c_1 <= ... <= c_{n-1};
    sum_{i even} c_i <= budget_even;
    sum_{i odd} c_i <= budget_odd.

Minimize sum_{i=0}^{n-1} f[i][c_i].

Return a tuple (minimum_cost, caps), where caps is the list of chosen caps. If several cap lists attain the minimum, return the lexicographically smallest one.

Input size limits: n <= 2000, M <= 1000, and the solution must handle the largest sizes in about one second.

Worked example:
    n = 2
    M = 2
    f = [[10, 5, 9], [20, 8, 12]]
    budget_even = 1
    budget_odd = 2

    The increments for f[0] are [-5, 4], and for f[1] are [-12, 4], so both are convex.
    Caps must satisfy c_0 <= c_1, c_0 <= 1, c_1 <= 2.
    The optimal choice is c_0 = 1, c_1 = 1, with cost f[0][1] + f[1][1] = 5 + 8 = 13.
    Return (13, [1, 1]).
'''

ENTRY = "slope_trick_prefix_cap_plan"


def brute(n, M, f, budget_even, budget_odd):
    import itertools

    best_cost = None
    best_caps = None
    for caps in itertools.combinations_with_replacement(range(M + 1), n):
        even_sum = 0
        odd_sum = 0
        for i in range(n):
            if i % 2 == 0:
                even_sum += caps[i]
            else:
                odd_sum += caps[i]
        if even_sum > budget_even or odd_sum > budget_odd:
            continue
        cost = 0
        for i in range(n):
            cost += f[i][caps[i]]
        if best_cost is None or cost < best_cost:
            best_cost = cost
            best_caps = list(caps)
    return best_cost, best_caps


def gen_small(rng):
    fixed = [
        (0, 0, [], 0, 0),
        (1, 0, [[7]], 0, 0),
        (1, 2, [[10, 5, 9]], 1, 1),
        (2, 2, [[10, 5, 9], [20, 8, 12]], 1, 2),
        (2, 1, [[0, 1], [0, 2]], 0, 0),
        (3, 3, [[3, 1, 2, 4], [4, 2, 3, 5], [5, 3, 4, 6]], 2, 2),
        (2, 2, [[0, 0, 0], [0, 0, 0]], 2, 2),
        (4, 2, [[8, 4, 6], [9, 5, 7], [10, 6, 8], [11, 7, 9]], 3, 3),
        (5, 3, [[6, 2, 3, 5], [7, 3, 4, 6], [8, 4, 5, 7], [9, 5, 6, 8], [10, 6, 7, 9]], 4, 4),
        (1, 3, [[0, -1, -2, -1]], 3, 0),
    ]
    cases = list(fixed)
    while len(cases) < 30:
        n = rng.randint(0, 5)
        M = rng.randint(0, 4)
        if n == 0:
            budget_even = 0
            budget_odd = 0
        else:
            budget_even = rng.randint(0, 4)
            budget_odd = rng.randint(0, 4)
        f = []
        for _ in range(n):
            start = rng.randint(-4, 4)
            prev = rng.randint(-2, 1)
            vals = [start]
            cur = start
            for _ in range(M):
                prev += rng.choice([0, 1, 2])
                cur += prev
                vals.append(cur)
            f.append(vals)
        cases.append((n, M, f, budget_even, budget_odd))
    return cases


def gen_large(rng):
    cases = []
    for case_index in range(3):
        n = 2000
        M = 1000
        f = []
        for _ in range(n):
            r = rng.randint(0, 2)
            vals = [0]
            cur = 0
            for j in range(1, M + 1):
                d = min(5, r + (j - 1) // 250 - 3)
                cur += d
                vals.append(cur)
            f.append(vals)
        budget_even = 6000 + case_index * 500
        budget_odd = 6500 + case_index * 500
        cases.append((n, M, f, budget_even, budget_odd))
    return cases
