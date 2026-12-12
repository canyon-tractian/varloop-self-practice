import random

SPEC = '''
reroot_tree_prefix_xor_cutoff_count(n, parent, values, threshold)

Given a rooted tree with n nodes (0-indexed), parent[i] is the parent of i in the original rooting, parent[0] == -1, and parent[i] < i for i > 0. values[i] is a nonnegative integer. threshold is a positive integer.

For every possible new root r in 0..n-1, consider the tree rooted at r. For every node v, take the path from r to v and let its values be b_0, ..., b_{L-1}, where L is the number of nodes on that path. For each prefix length i in 1..L, compute P_i = b_0 xor b_1 xor ... xor b_{i-1}. Define cutoff(r, v) as the smallest i in 1..L such that P_i >= threshold; if no such i exists, cutoff(r, v) = L + 1.

Return a list ans of length n, where ans[r] is the number of nodes v such that cutoff(r, v) < threshold. A cutoff exactly equal to threshold is not counted.

Input size limits: 1 <= n <= 20000, 0 <= values[i] <= 10^9, 1 <= threshold <= 10^9. The solution must handle the largest sizes in about a second.

Worked example:
n = 2
parent = [-1, 0]
values = [1, 2]
threshold = 2
For r = 0: node 0 has path [1], no prefix reaches 2, cutoff = 2; node 1 has path [1, 2], prefix xors are 1 and 3, cutoff = 2. Neither cutoff is < 2, so ans[0] = 0.
For r = 1: node 1 has path [2], cutoff = 1; node 0 has path [2, 1], first prefix xor is 2, cutoff = 1. Both cutoffs are < 2, so ans[1] = 2.
Return [0, 2].
'''

ENTRY = "reroot_tree_prefix_xor_cutoff_count"

def brute(n, parent, values, threshold):
    adj = [[] for _ in range(n)]
    for i in range(1, n):
        p = parent[i]
        adj[p].append(i)
        adj[i].append(p)

    ans = []
    for r in range(n):
        count = 0
        stack = [(r, -1, [values[r]])]
        while stack:
            v, pv, path = stack.pop()
            cutoff = len(path) + 1
            x = 0
            for i, val in enumerate(path, start=1):
                x ^= val
                if x >= threshold:
                    cutoff = i
                    break
            if cutoff < threshold:
                count += 1
            for u in adj[v]:
                if u != pv:
                    stack.append((u, v, path + [values[u]]))
        ans.append(count)
    return ans

def gen_small(rng):
    cases = [
        (1, [-1], [0], 1),
        (1, [-1], [5], 1),
        (2, [-1, 0], [1, 2], 2),
        (2, [-1, 0], [2, 1], 2),
        (2, [-1, 0], [1, 2], 100),
        (3, [-1, 0, 0], [5, 3, 6], 4),
        (3, [-1, 0, 1], [1, 2, 4], 3),
        (4, [-1, 0, 1, 1], [0, 0, 0, 0], 1),
        (5, [-1, 0, 1, 2, 2], [7, 8, 9, 10, 11], 100),
        (6, [-1, 0, 1, 2, 3, 4], [3, 1, 4, 1, 5, 9], 2),
    ]
    for _ in range(30):
        n = rng.randint(1, 6)
        parent = [-1]
        for i in range(1, n):
            parent.append(rng.randrange(i))
        values = [rng.randint(0, 20) for _ in range(n)]
        threshold = rng.randint(1, 15)
        cases.append((n, parent, values, threshold))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 20000
        parent = [-1]
        for i in range(1, n):
            parent.append(rng.randrange(i))
        values = [rng.randint(0, 10 ** 9) for _ in range(n)]
        threshold = rng.randint(1, 10 ** 9)
        cases.append((n, parent, values, threshold))
    return cases
