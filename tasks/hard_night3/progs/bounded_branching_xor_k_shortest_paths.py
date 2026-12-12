SPEC = '''
bounded_branching_xor_k_shortest_paths(n, edges, s, t, k, budget, max_branch)

You are given a directed graph with n vertices numbered 0..n-1. edges is a list of (u, v, w), where 0 <= u,v < n and w is either 0 or 1. The graph is bounded-branching: every vertex has outdegree at most max_branch. Cycles are allowed, but a path is valid only if its length is at most budget.

The xor-cost of a path is the bitwise XOR of the weights of its edges. The length of a path is the number of edges. A path from s to t is a sequence of vertices starting at s, ending at t, and following edges. If s == t, the one-vertex path [s] is valid with length 0 and xor-cost 0.

Return the k shortest paths from s to t, ordered primarily by xor-cost, then by path length, then by lexicographic vertex sequence. Return a list of lists of vertex indices. If fewer than k valid paths exist, return all of them. If k <= 0 or budget < 0, return [].

Input limits: n <= 80, k <= 10, budget <= 18, max_branch <= 3, edge weights in {0, 1}. The solution must handle the largest sizes in about a second.

Worked example:
n = 4
edges = [(0, 1, 0), (0, 2, 1), (1, 3, 0), (2, 3, 0)]
s = 0, t = 3, k = 2, budget = 2, max_branch = 2
Valid paths: [0, 1, 3] with xor-cost 0 and length 2; [0, 2, 3] with xor-cost 1 and length 2.
Return: [[0, 1, 3], [0, 2, 3]]
'''

ENTRY = "bounded_branching_xor_k_shortest_paths"

def brute(n, edges, s, t, k, budget, max_branch):
    if k <= 0 or budget < 0:
        return []
    adj = [[] for _ in range(n)]
    for u, v, w in edges:
        adj[u].append((v, w))

    found = []
    path = [s]

    def dfs(u, xor_cost, length):
        if u == t:
            found.append((xor_cost, length, tuple(path)))
            return
        if length == budget:
            return
        for v, w in adj[u]:
            path.append(v)
            dfs(v, xor_cost ^ w, length + 1)
            path.pop()

    dfs(s, 0, 0)
    found.sort(key=lambda item: (item[0], item[1], item[2]))
    return [list(item[2]) for item in found[:k]]

def gen_small(rng):
    return [
        (1, [], 0, 0, 1, 0, 0),
        (1, [], 0, 0, 0, 0, 0),
        (1, [], 0, 0, -1, 0, 0),
        (2, [], 0, 1, 1, 1, 1),
        (2, [(0, 1, 0)], 0, 1, 1, 1, 1),
        (2, [(0, 1, 1)], 0, 1, 1, 1, 1),
        (2, [(0, 1, 1)], 0, 1, 2, 1, 1),
        (2, [(0, 1, 1)], 0, 1, 1, 0, 1),
        (3, [(0, 1, 0), (1, 2, 0)], 0, 2, 1, 2, 1),
        (3, [(0, 1, 1), (1, 2, 1)], 0, 2, 1, 2, 1),
        (3, [(0, 1, 1), (1, 2, 0)], 0, 2, 1, 2, 1),
        (4, [(0, 1, 0), (0, 2, 0), (1, 3, 0), (2, 3, 0)], 0, 3, 2, 2, 2),
        (4, [(0, 1, 1), (0, 2, 0), (1, 3, 0), (2, 3, 0)], 0, 3, 2, 2, 2),
        (3, [(0, 0, 1), (0, 2, 0)], 0, 2, 1, 2, 2),
        (3, [(0, 0, 1), (0, 2, 0)], 0, 2, 1, 1, 2),
        (3, [(0, 1, 1), (1, 1, 1), (1, 2, 0)], 0, 2, 2, 3, 2),
        (4, [(0, 1, 1), (1, 2, 1), (2, 3, 1)], 0, 3, 1, 3, 1),
        (4, [(0, 1, 1), (1, 2, 1), (2, 3, 0)], 0, 3, 1, 3, 1),
        (5, [(0, 1, 0), (1, 2, 0), (2, 3, 0), (3, 4, 0)], 0, 4, 1, 4, 1),
        (5, [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 4, 1)], 0, 4, 1, 4, 1),
        (5, [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 4, 0)], 0, 4, 1, 4, 1),
        (3, [(0, 1, 0), (1, 0, 0), (1, 2, 0)], 0, 2, 1, 4, 2),
        (3, [(0, 1, 1), (1, 0, 1), (1, 2, 0)], 0, 2, 2, 4, 2),
        (2, [(0, 1, 0)], 1, 0, 1, 1, 1),
        (2, [(0, 1, 0)], 0, 0, 1, 1, 1),
        (3, [(0, 1, 0), (1, 2, 0), (2, 0, 0)], 0, 2, 1, 5, 1),
        (4, [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 0, 1)], 0, 3, 1, 4, 1),
        (2, [(0, 1, 1)], 0, 1, 3, 1, 1),
        (3, [(0, 1, 0), (1, 2, 1)], 0, 2, 1, 1, 1),
        (3, [(0, 1, 0), (1, 2, 1)], 0, 2, 1, 2, 1),
    ]

def gen_large(rng):
    result = []
    for _ in range(3):
        n = 80
        s = 0
        t = n - 1
        k = 5
        budget = 18
        max_branch = 3
        edges = []
        for u in range(n):
            if u == s:
                others = [v for v in range(n) if v != s and v != t]
                rng.shuffle(others)
                neighbors = [t] + others[:2]
            else:
                neighbors = rng.sample(range(n), 3)
            for v in neighbors:
                edges.append((u, v, rng.randint(0, 1)))
        result.append((n, edges, s, t, k, budget, max_branch))
    return result
