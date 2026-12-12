SPEC = '''
tree_reroot_min_xor_path_second_order_label(n, parent, values)

You are given a tree with n nodes labeled 0..n-1, rooted at node 0. parent[0] == -1 and for i >= 1, 0 <= parent[i] < i, so parent defines a valid rooted tree. values[i] is an integer in [0, 15].

For a chosen root r, consider every node x and compute xor_path_cost(r, x) as the XOR of values[y] over all nodes y on the unique path from r to x, including r and x.

Return a list ans of length n. For n == 0 return []. For n == 1 return [None]. Otherwise ans[r] is the second-smallest element, with multiplicity, of the multiset { xor_path_cost(r, x) : x = 0..n-1 }. Ties are handled by sorting the multiset ascending and taking the second element.

Input limits: 0 <= n <= 200000; parent is length n and valid; values is length n with values[i] in [0, 15]. The largest inputs must be handled in about one second.

Worked example:
n = 4
parent = [-1, 0, 1, 2]
values = [1, 2, 3, 4]
ans = [1, 2, 1, 4]
'''

ENTRY = "tree_reroot_min_xor_path_second_order_label"

def brute(n, parent, values):
    if n == 0:
        return []
    adj = [[] for _ in range(n)]
    for i in range(1, n):
        p = parent[i]
        adj[p].append(i)
        adj[i].append(p)

    ans = []
    for r in range(n):
        costs = []
        visited = [False] * n
        stack = [(r, values[r])]
        visited[r] = True
        while stack:
            u, acc = stack.pop()
            costs.append(acc)
            for v in adj[u]:
                if not visited[v]:
                    visited[v] = True
                    stack.append((v, acc ^ values[v]))
        if len(costs) == 1:
            ans.append(None)
        else:
            costs.sort()
            ans.append(costs[1])
    return ans

def gen_small(rng):
    cases = [
        (0, [], []),
        (1, [-1], [7]),
        (2, [-1, 0], [5, 5]),
        (2, [-1, 0], [0, 15]),
        (3, [-1, 0, 0], [1, 2, 3]),
        (3, [-1, 0, 1], [1, 2, 3]),
        (4, [-1, 0, 1, 2], [1, 2, 3, 4]),
        (4, [-1, 0, 0, 0], [9, 9, 9, 9]),
        (5, [-1, 0, 1, 2, 3], [15, 15, 15, 15, 15]),
        (5, [-1, 0, 0, 1, 1], [3, 3, 7, 3, 7]),
        (6, [-1, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0]),
        (6, [-1, 0, 1, 2, 3, 4], [15, 14, 13, 12, 11, 10]),
    ]
    while len(cases) < 30:
        n = rng.randint(1, 6)
        parent = [-1]
        for i in range(1, n):
            parent.append(rng.randrange(i))
        values = [rng.randint(0, 3) for _ in range(n)]
        cases.append((n, parent, values))
    return cases[:30]

def gen_large(rng):
    n = 200000
    chain_parent = [-1] + list(range(n - 1))
    chain_values = [rng.randint(0, 15) for _ in range(n)]
    star_parent = [-1] + [0] * (n - 1)
    star_values = [rng.randint(0, 15) for _ in range(n)]
    comb_parent = [-1] + [(i - 1) // 2 for i in range(1, n)]
    comb_values = [rng.randint(0, 15) for _ in range(n)]
    return [
        (n, chain_parent, chain_values),
        (n, star_parent, star_values),
        (n, comb_parent, comb_values),
    ]
