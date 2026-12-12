import random
import itertools

SPEC = '''
tree_dp_conflict_budget_count(n, parent, budgets, costs, cost_limit, num_colors)

You are given a rooted tree on n nodes numbered 0..n-1. Node 0 is the root.
parent[0] is -1, and for i >= 1 parent[i] is the parent of i. The children of a node p are exactly the nodes i >= 1 with parent[i] == p.

Each node i is assigned a color c_i in {0, ..., num_colors - 1}.
For every node i, define conflict(i) as the number of children j of i such that c_j == c_i.
The assignment is locally valid at i iff conflict(i) <= budgets[i].
The root color cost is costs[c_0]. The assignment is globally valid iff costs[c_0] <= cost_limit.

Return the number of globally and locally valid assignments, modulo 10**9 + 7.

Input limits:
- 1 <= n <= 3000.
- 1 <= num_colors <= 3.
- 0 <= budgets[i] <= 2.
- 0 <= costs[x] <= 100.
- 0 <= cost_limit <= 100.
- parent is a valid rooted tree parent array.

The solution must handle the largest sizes in about a second.

Worked example:
tree_dp_conflict_budget_count(2, [-1, 0], [0, 0], [5, 1, 10], 2, 3)
returns 2.
Reason: the root color must have cost <= 2, so c_0 = 1. The root budget is 0, so the child cannot have color 1; the child may be color 0 or 2. The child has no children, so its budget is satisfied. Thus there are 2 assignments.
'''

ENTRY = "tree_dp_conflict_budget_count"


def brute(n, parent, budgets, costs, cost_limit, num_colors):
    MOD = 10 ** 9 + 7
    children = [[] for _ in range(n)]
    for i in range(1, n):
        children[parent[i]].append(i)

    total = 0
    for assign in itertools.product(range(num_colors), repeat=n):
        ok = True
        for i in range(n):
            ci = assign[i]
            cnt = 0
            for j in children[i]:
                if assign[j] == ci:
                    cnt += 1
            if cnt > budgets[i]:
                ok = False
                break
        if not ok:
            continue
        if costs[assign[0]] <= cost_limit:
            total = (total + 1) % MOD
    return total


def gen_small(rng):
    cases = [
        (1, [-1], [0], [0, 1], 0, 2),
        (1, [-1], [5], [3, 4], 10, 2),
        (2, [-1, 0], [0, 0], [1, 1], 0, 2),
        (2, [-1, 0], [0, 0], [0, 1], 0, 2),
        (2, [-1, 0], [1, 0], [0, 5], 0, 2),
        (2, [-1, 0], [5, 0], [0, 9], 0, 2),
        (3, [-1, 0, 1], [0, 0, 0], [0, 0], 0, 2),
        (3, [-1, 0, 1], [1, 1, 1], [0, 0], 0, 2),
        (4, [-1, 0, 0, 0], [1, 0, 0, 0], [0, 9], 0, 2),
        (4, [-1, 0, 0, 0], [3, 0, 0, 0], [0, 9], 0, 2),
        (3, [-1, 0, 1], [1, 1, 1], [0], 0, 1),
        (2, [-1, 0], [0, 0], [0, 0], 0, 1),
        (5, [-1, 0, 1, 2, 2], [0, 0, 0, 0, 0], [0, 1], 0, 2),
    ]
    for _ in range(15):
        n = rng.randint(1, 5)
        m = rng.randint(1, 3)
        parent = [-1]
        for i in range(1, n):
            parent.append(rng.randrange(i))
        budgets = [rng.randint(0, 2) for _ in range(n)]
        costs = [rng.randint(0, 4) for _ in range(m)]
        cost_limit = rng.randint(0, 4)
        cases.append((n, parent, budgets, costs, cost_limit, m))
    return cases


def gen_large(rng):
    n = 3000
    m = 3

    path_parent = [-1] + list(range(n - 1))
    path_budgets = [rng.choice([0, 1, 2]) for _ in range(n)]
    path_costs = [rng.randint(0, 20) for _ in range(m)]
    path_limit = rng.randint(0, 20)

    star_parent = [-1] + [0] * (n - 1)
    star_budgets = [rng.choice([0, 1, 2]) for _ in range(n)]
    star_costs = [rng.randint(0, 20) for _ in range(m)]
    star_limit = rng.randint(0, 20)

    random_parent = [-1]
    for i in range(1, n):
        random_parent.append(rng.randrange(i))
    random_budgets = [rng.choice([0, 1, 2]) for _ in range(n)]
    random_costs = [rng.randint(0, 20) for _ in range(m)]
    random_limit = rng.randint(0, 20)

    return [
        (n, path_parent, path_budgets, path_costs, path_limit, m),
        (n, star_parent, star_budgets, star_costs, star_limit, m),
        (n, random_parent, random_budgets, random_costs, random_limit, m),
    ]
